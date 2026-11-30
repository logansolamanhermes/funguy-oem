#!/usr/bin/env python3
"""Copy spec + form sources from the private repo into this public repo,
stripping commercial and identifying information.

Run this INSTEAD of copying files by hand. It fails loudly if anything
identifiable survives, so a leak cannot be committed by accident.

Usage:  python3 sync_private.py [path-to-private-repo]
        python3 build_site.py
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRIVATE = sys.argv[1] if len(sys.argv) > 1 else "/home/ubuntu/agents/regina/fungisocolatae"

# (source relative to private repo, destination relative to this repo)
FILES = [
    ("spec/FGC-MPS-001-master-manufacturing-spec.md", "spec/FGC-MPS-001-master-manufacturing-spec.md"),
    ("spec/FGC-MPS-001-decisions-worksheet.md", "spec/FGC-MPS-001-decisions-worksheet.md"),
    ("spec/FGC-DIM-001-bar-and-pack-dimensions.md", "spec/FGC-DIM-001-bar-and-pack-dimensions.md"),
    ("templates/factory-pack/FG-PO-001-purchase-order.md", "forms/FG-PO-001-purchase-order.md"),
    ("templates/factory-pack/FG-SPEC-001-product-spec.md", "forms/FG-SPEC-001-product-spec.md"),
    ("templates/factory-pack/FG-SPEC-002-extract-spec.md", "forms/FG-SPEC-002-extract-spec.md"),
    ("templates/factory-pack/quality-agreement.md", "forms/quality-agreement.md"),
]

# Ordered replacements. Longest/most specific first.
SUBS = [
    # supplier identity -> placeholder
    (r"好田興業有限公司\s*Good Farms Harvest Ltd\.?", "[SUPPLIER LEGAL NAME / \u4f9b\u61c9\u5546\u540d\u7a31]"),
    (r"Good Farms Harvest Ltd\.?", "[SUPPLIER LEGAL NAME]"),
    (r"\u597d\u7530\u8208\u696d\u6709\u9650\u516c\u53f8", "[SUPPLIER LEGAL NAME]"),
    (r"劉祐銘", "[OEM SIGNATORY]"),
    (r"ymliu@good-farms\.tw", "[EMAIL]"),
    (r"0928657010", "[PHONE]"),
    (r"臺中市西屯區市政北二路282號21樓之11", "[SUPPLIER ADDRESS]"),
    (r"21 F\.-11, No\. 282, Shizheng N\. 2nd Rd\., Xitun Dist\., Taichung City 407024, Taiwan",
     "[SUPPLIER ADDRESS]"),
    # quotation identifiers and prices
    (r"20260804A02", "[QUOTATION REFERENCE]"),
    (r"NT\$\s?170", "NT$[PRICE]"),
    (r"NT\$\s?140", "NT$[PRICE]"),
    (r"NT\$\s?100(?!\d)", "NT$[PRICE]"),
    (r"NT\$\s?25,?000", "NT$[MOULD FEE]"),
    (r"NT\$\s?150,?000", "NT$[THRESHOLD]"),
    # internal strategy references
    (r"`?docs/0\d`?", "internal reference"),
    (r"`?docs/1\d`?", "internal reference"),
    (r"`?docs/2\d`?", "internal reference"),
    (r"`?brand-style-guide\.md`?", "the brand guide"),
    (r"`?web-direction\.md`?", "the web direction"),
    (r"`?brand-asset-suite\.md`?", "the asset suite"),
    (r"US\$\s?5 all-in", "an earlier cost assumption"),
    (r"US\$5", "an earlier figure"),
    (r"the US\$5 assumption in docs/14", "the earlier cost assumption"),
    (r"~US\$\s?5/bar", "an earlier cost assumption"),
    (r"Fungi Socolatae project minutes, 6 Nov 2026",
     "project source documents (not published)"),
    (r"Logan-supplied[^.\n]*", "Buyer-supplied inputs"),
    (r"Buyer, 16 Nov 2026", "Buyer measurement"),
]

LEAK_PATTERNS = [
    "好田", "Good Farms", "劉祐銘", "ymliu", "0928657010",
    "NT$170", "NT$140", "20260804A02", "docs/0", "docs/1", "docs/2",
    "US$5", "brand-style-guide.md", "web-direction.md",
]


def sanitise(text: str) -> str:
    for pattern, repl in SUBS:
        text = re.sub(pattern, repl, text)
    return text


def main() -> int:
    missing = [s for s, _ in FILES if not os.path.exists(os.path.join(PRIVATE, s))]
    if missing:
        print("MISSING SOURCE FILES:")
        for m in missing:
            print("  " + m)
        return 1

    written = []
    for src, dst in FILES:
        with open(os.path.join(PRIVATE, src), encoding="utf-8") as fh:
            raw = fh.read()
        clean = sanitise(raw)
        out = os.path.join(HERE, dst)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        written.append(dst)

    # hard gate: refuse to leave a leak in the tree
    leaks = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__"}]
        for name in files:
            if not name.endswith((".md", ".html")):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8", errors="ignore") as fh:
                body = fh.read()
            for pat in LEAK_PATTERNS:
                if pat in body:
                    leaks.append((os.path.relpath(path, HERE), pat))

    print(f"synced {len(written)} file(s):")
    for w in written:
        print("  " + w)

    if leaks:
        print("\n*** LEAK DETECTED — DO NOT COMMIT ***")
        for path, pat in leaks:
            print(f"  {path}: {pat}")
        return 2

    print("\nleak scan: clean")
    print("next: python3 build_site.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
