#!/usr/bin/env python3
"""Build the public GitHub Pages HTML from the markdown sources.

Mobile-first: sticky-free single column, horizontally scrollable tables with a
swipe hint, FILL fields highlighted, lock glyph rendered as a text badge so it
does not depend on emoji fonts.

Usage:  python3 build_site.py
Output: index.html + spec/*.html + forms/*.html in this directory.
"""
import html as H
import os
import re

REPO = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{--ink:#161311;--paper:#F2ECE1;--gold:#D4AF6A;--bronze:#8C6239;--cobalt:#1B4DFF;
--rule:rgba(22,19,17,.16);--muted:#6b5c4c}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{background:var(--paper);color:var(--ink);
font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Arial,sans-serif;
-webkit-font-smoothing:antialiased;padding:0 0 60px}
a{color:var(--bronze);text-decoration:none;border-bottom:1px solid rgba(140,98,57,.35)}
a:active{color:var(--cobalt)}
.wrap{max-width:760px;margin:0 auto;padding:0 18px}
header{background:var(--ink);color:var(--paper);padding:26px 0 22px;margin-bottom:26px}
header .wrap{padding:0 18px}
.eyebrow{font:600 10px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.18em;
text-transform:uppercase;color:var(--gold);margin-bottom:10px;display:block}
header h1{font-size:clamp(22px,6vw,30px);line-height:1.15;letter-spacing:-.02em;font-weight:800}
header p{color:rgba(242,236,225,.72);font-size:13.5px;margin-top:8px}
.back{display:inline-block;margin-top:14px;font:600 11px/1 ui-monospace,monospace;
letter-spacing:.12em;text-transform:uppercase;color:var(--gold);border:0}
h1,h2,h3,h4{line-height:1.22;letter-spacing:-.015em}
h1{font-size:clamp(24px,7vw,34px);margin:0 0 14px}
h2{font-size:clamp(19px,5vw,24px);margin:38px 0 12px;padding-top:16px;border-top:1px solid var(--rule)}
h3{font-size:17px;margin:26px 0 8px}
h4{font-size:15px;margin:20px 0 6px;color:var(--bronze)}
p,li{font-size:15.5px}
p{margin:0 0 12px}
ul,ol{margin:0 0 14px 20px}
li{margin-bottom:7px}
strong{font-weight:700}
code{font:600 .88em/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;background:rgba(22,19,17,.055);
padding:1.5px 5px;border-radius:2px;word-break:break-word}
hr{border:0;border-top:1px solid var(--rule);margin:26px 0}
blockquote{border-left:3px solid var(--gold);background:rgba(212,175,106,.13);
padding:12px 14px;margin:14px 0;font-size:14.5px}
blockquote p{margin:0 0 6px}
blockquote p:last-child{margin:0}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:14px 0 0;
border:1px solid var(--rule);border-radius:3px;background:rgba(255,255,255,.42)}
table{border-collapse:collapse;width:100%;min-width:440px;font-size:13.5px}
th{background:rgba(22,19,17,.06);text-align:left;font:700 10.5px/1.35 ui-monospace,monospace;
letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding:9px 10px;
border-bottom:1px solid var(--rule);white-space:nowrap}
td{padding:9px 10px;border-bottom:1px solid var(--rule);vertical-align:top}
tr:last-child td{border-bottom:0}
.swipe{font:600 10px/1.4 ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;
color:var(--bronze);margin:6px 0 18px;opacity:.8}
.fill{background:#FFF3C4;box-shadow:0 0 0 1px #E8CF7A inset;border-radius:2px;font-weight:600;
padding:1px 4px;font-size:.92em}
.lock{display:inline-block;font:700 9px/1 ui-monospace,monospace;letter-spacing:.1em;
text-transform:uppercase;color:#fff;background:var(--cobalt);padding:3px 6px;border-radius:2px;
vertical-align:1px;white-space:nowrap}
.chk{list-style:none;margin-left:0}
.chk li{padding-left:24px;position:relative}
.chk li:before{content:"\\2610";position:absolute;left:0;color:var(--bronze);font-size:15px}
.cards{display:grid;gap:12px;margin:18px 0 8px}
.card{display:block;background:#fff;border:1px solid var(--rule);border-radius:4px;
padding:16px 16px 14px}
.card:active{background:#fffdf5}
.card .t{font-weight:800;font-size:16px;display:block;color:var(--ink);margin-bottom:4px}
.card .d{font-size:13.5px;color:var(--muted);display:block;line-height:1.5}
.card .m{font:600 10px/1 ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;
color:var(--bronze);display:block;margin-bottom:8px}
.warn{background:var(--ink);color:var(--paper);border-radius:4px;padding:16px 16px 14px;margin:20px 0}
.warn .h{font:700 10.5px/1.4 ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;
color:var(--gold);display:block;margin-bottom:8px}
.warn p{font-size:14.5px;color:rgba(242,236,225,.9);margin:0}
.warn code{background:rgba(242,236,225,.14);color:var(--paper)}
footer{margin-top:44px;padding-top:18px;border-top:1px solid var(--rule);
font-size:12px;color:var(--muted)}
@media(prefers-color-scheme:dark){
  body{background:#171310;color:#EDE6DA}
  a{color:var(--gold)}
  header{background:#0F0C0A}
  .tw{background:rgba(255,255,255,.04)}
  th{background:rgba(255,255,255,.06);color:#B9AA93}
  td,th{border-color:rgba(237,230,218,.16)}
  code{background:rgba(255,255,255,.1);color:#F5EEE2}
  .card{background:#211B16;border-color:rgba(237,230,218,.16)}
  .card .t{color:#EDE6DA}
  .card .d{color:#B9AA93}
  .fill{background:#4A3D10;box-shadow:0 0 0 1px #8A7326 inset;color:#FFE9A8}
  .warn{background:#0F0C0A}
  h2{border-color:rgba(237,230,218,.16)}
}
"""

SEPARATOR = re.compile(r"^[\s|:\-]+$")


def inline(s: str) -> str:
    s = H.escape(s)
    s = re.sub(r"\[\s*FILL[^\]]*\]", lambda m: f'<span class="fill">{m.group(0)}</span>', s)
    s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
    s = re.sub(r"(?<![\w*])\*\*(.+?)\*\*(?![\w*])", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    s = s.replace("\U0001F512", '<span class="lock">locked</span>')
    return s


def _is_sep(row: str) -> bool:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return bool(cells) and all(c and set(c) <= set("-: ") for c in cells)


def md_to_html(md: str) -> str:
    out, i, lines = [], 0, md.split("\n")
    while i < len(lines):
        st = lines[i].strip()
        if st.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                i += 1
            i += 1
            continue
        if not st:
            i += 1
            continue

        if st.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            header, body = None, rows
            if len(rows) >= 2 and _is_sep(rows[1]):
                header = [c.strip() for c in rows[0].strip("|").split("|")]
                body = rows[2:]
            body = [r for r in body if not _is_sep(r)]
            h = ['<div class="tw"><table>']
            if header:
                h.append("<tr>" + "".join(f"<th>{inline(c)}</th>" for c in header) + "</tr>")
            for r in body:
                cs = [c.strip() for c in r.strip("|").split("|")]
                h.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cs) + "</tr>")
            h.append("</table></div>")
            if len(body) > 3:
                h.append('<p class="swipe">swipe the table sideways &rarr;</p>')
            out.append("".join(h))
            continue

        if st == "---":
            out.append("<hr>")
            i += 1
            continue
        for hashes, tag in ((4, "h4"), (3, "h3"), (2, "h2"), (1, "h1")):
            if st.startswith("#" * hashes + " "):
                out.append(f"<{tag}>{inline(st[hashes + 1:])}</{tag}>")
                break
        else:
            if st.startswith(">"):
                buf = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    buf.append(inline(lines[i].strip().lstrip(">").strip()))
                    i += 1
                out.append("<blockquote>" + "".join(f"<p>{b}</p>" for b in buf if b) + "</blockquote>")
                continue
            if re.match(r"^- \[[ xX]\] ", st):
                items = []
                while i < len(lines) and re.match(r"^- \[[ xX]\] ", lines[i].strip()):
                    items.append(inline(re.sub(r"^- \[[ xX]\] ", "", lines[i].strip())))
                    i += 1
                out.append('<ul class="chk">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
                continue
            if st.startswith("- "):
                items = []
                while i < len(lines) and lines[i].strip().startswith("- "):
                    items.append(inline(lines[i].strip()[2:]))
                    i += 1
                out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
                continue
            if re.match(r"^\d+\.\s", st):
                items = []
                while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                    items.append(inline(re.sub(r"^\d+\.\s", "", lines[i].strip())))
                    i += 1
                out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
                continue
            buf = [st]
            i += 1
            while i < len(lines):
                n = lines[i].strip()
                if (not n or n.startswith(("#", "|", ">", "- ", "```"))
                        or n == "---" or re.match(r"^\d+\.\s", n)):
                    break
                buf.append(n)
                i += 1
            out.append(f"<p>{inline(' '.join(buf))}</p>")
            continue
        i += 1
    return "\n".join(out)


def page(title: str, subtitle: str, body: str, back: bool = True) -> str:
    nav = '<a class="back" href="../index.html">&larr; All documents</a>' if back else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#161311">
<title>{H.escape(title)} &mdash; Fun Guy Chocolate OEM</title>
<style>{CSS}</style></head><body>
<header><div class="wrap"><span class="eyebrow">Fun Guy Chocolate &middot; OEM specification</span>
<h1>{H.escape(title)}</h1><p>{H.escape(subtitle)}</p>{nav}</div></header>
<main class="wrap">{body}
<footer>Fungi Socolatae LLC &middot; trading as Fun Guy Chocolate &middot; framework v0.1 &middot; CC BY 4.0<br>
Not legal, regulatory or food-safety advice.</footer>
</main></body></html>"""


DOCS = [
    ("spec/FGC-MPS-001-master-manufacturing-spec.md", "spec/master-manufacturing-spec.html",
     "Master Manufacturing Specification", "18 sections: make, pack, test, ship"),
    ("spec/FGC-DIM-001-bar-and-pack-dimensions.md", "spec/dimensions.html",
     "Bar & Pack Dimensions", "FGC-DIM-001 — measured sizes and three conflicts to resolve"),
    ("spec/FGC-MPS-001-decisions-worksheet.md", "spec/decisions-worksheet.html",
     "Decisions Worksheet", "Every blank reduced to a decision"),
    ("forms/FG-PO-001-purchase-order.md", "forms/purchase-order.html",
     "Purchase Order", "Order terms with quality and tooling attached"),
    ("forms/FG-SPEC-001-product-spec.md", "forms/product-spec.html",
     "Product Specification", "FG-SPEC-001 — the finished bar"),
    ("forms/FG-SPEC-002-extract-spec.md", "forms/extract-spec.html",
     "Extract Specification", "FG-SPEC-002 — the mushroom input"),
    ("forms/quality-agreement.md", "forms/quality-agreement.html",
     "Quality Agreement", "Standards, testing, acceptance, remedy"),
]

INDEX = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#161311">
<title>Fun Guy Chocolate &mdash; OEM Specification</title>
<style>{css}</style></head><body>
<header><div class="wrap"><span class="eyebrow">Fungi Socolatae LLC &middot; Fun Guy Chocolate</span>
<h1>OEM Manufacturing Specification</h1>
<p>How the bar is made, packed, tested and shipped &mdash; written so a contract
manufacturer can follow it line by line.</p></div></header>
<main class="wrap">
<div class="warn"><span class="h">Read this first</span>
<p>Section&nbsp;0 of the master spec is one blocking decision: 98&nbsp;g of
<strong>85% couverture</strong> plus 2&nbsp;g extract yields <strong>83.3%</strong>
cacao, so the honest label is 83%. Printing 85% requires
<strong>87% couverture</strong>. Everything else follows that choice.</p></div>
<h2>Documents</h2>
<div class="cards">{cards}</div>
<h2>What this framework enforces</h2>
<ul>
<li><strong>The dose is the product.</strong> A milligram figure without species,
plant part, extraction ratio and assay method is not a specification.</li>
<li><strong>No number prints before the lab returns.</strong> Specs, artwork and web
pages say &ldquo;awaiting report&rdquo; until a real third-party COA exists.</li>
<li><strong>Bloom is measurable.</strong> A maximum bloom rate on arrival replaces
&ldquo;bloom is normal&rdquo;, with retained samples to prove cause.</li>
<li><strong>Tooling belongs to the brand.</strong> Buyer-paid moulds are marked,
returned, never reused for another customer.</li>
<li><strong>Quality is a release gate.</strong> Pass/fail criteria with a remedy
ladder: rework &rarr; credit &rarr; replacement &rarr; termination.</li>
</ul>
<h2>How to use it</h2>
<ol>
<li>Read Section&nbsp;0. Decide the cacao figure.</li>
<li>Fill the decisions worksheet top to bottom &mdash; it is ordered by dependency.</li>
<li>Send the factory the spec, product spec, extract spec and quality agreement.
Ask what they cannot meet <em>before</em> quoting.</li>
<li>Make and sign a golden sample. It becomes the definition of &ldquo;correct&rdquo;.</li>
<li>No deposit before the manufacturing agreement, IP assignment and signed golden
sample exist.</li>
</ol>
<footer>Documentation CC BY 4.0 &mdash; adapt freely, credit &ldquo;Fun Guy Chocolate
OEM Specification&rdquo;.<br>Not legal, regulatory or food-safety advice. Commercial
terms and supplier identities are not published.</footer>
</main></body></html>"""


def main() -> None:
    built = []
    for src, dst, title, sub in DOCS:
        md = open(os.path.join(REPO, src), encoding="utf-8").read()
        out = page(title, sub, md_to_html(md))
        path = os.path.join(REPO, dst)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(out)
        built.append((dst, len(out)))

    cards = "\n".join(
        f'<a class="card" href="{dst}"><span class="m">{dst.split("/")[0]}</span>'
        f'<span class="t">{t}</span><span class="d">{d}</span></a>'
        for _, dst, t, d in DOCS
    )
    with open(os.path.join(REPO, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(INDEX.format(css=CSS, cards=cards))
    built.append(("index.html", len(INDEX)))

    for name, size in built:
        print(f"{name:46} {size:>8,} bytes")


if __name__ == "__main__":
    main()
