#!/usr/bin/env python3
"""Build the /zh-tw/ (Traditional Chinese, Taiwan) edition of the OEM site.

Reuses the English builder's CSS and markdown renderer by importing it, then
emits Chinese chrome around the same card layout. Chinese needs no
sentence-casing, so headings pass through untouched.

Run:  python3 build_zh.py   (after the zh-tw markdown is in place)
"""
import html as H
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_site as en  # noqa: E402  (reuse CSS, md_body, split_sections)

ZH_ROOT = os.path.join(HERE, "zh-tw")

DOCS_ZH = [
    ("spec/FGC-MPS-001-master-manufacturing-spec.md", "spec/master-manufacturing-spec.html",
     "製造規範總表", "規範"),
    ("spec/FGC-DIM-001-bar-and-pack-dimensions.md", "spec/dimensions.html",
     "磚體、模具與包裝尺寸", "規範"),
    ("forms/FG-PO-001-purchase-order.md", "forms/purchase-order.html",
     "採購訂單", "表單"),
    ("forms/FG-SPEC-001-product-spec.md", "forms/product-spec.html",
     "產品規格書", "表單"),
    ("forms/FG-SPEC-002-extract-spec.md", "forms/extract-spec.html",
     "萃取物規格書", "表單"),
    ("forms/quality-agreement.md", "forms/quality-agreement.html",
     "品質協議", "表單"),
]

EXTRA_CSS = """
/* 7 documents: 4-up then 3-up, centred row avoids a hole in the grid */
.docs{grid-template-columns:repeat(4,minmax(0,1fr));}
@media(max-width:1100px){.docs{grid-template-columns:repeat(3,minmax(0,1fr));}}
@media(max-width:820px){.docs{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media(max-width:560px){.docs{grid-template-columns:1fr;}}

:lang(zh-Hant-TW), .zh body { font-family: "Inter","Noto Sans TC","PingFang TC","Microsoft JhengHei",ui-sans-serif,system-ui,sans-serif; }
h1,h2,.brand,.metric .v{ font-family:"Space Grotesk","Noto Sans TC","PingFang TC",ui-sans-serif,system-ui,sans-serif; }
body{ line-height:1.75; }
h1{ line-height:1.35; letter-spacing:0; }
.card>.head h2{ line-height:1.45; letter-spacing:0; }
.lede{ line-height:1.8; }
.card p,.card li,.blk p{ line-height:1.8; }
table{ font-size:13px; line-height:1.6; }
th{ letter-spacing:.02em; text-transform:none; font-size:11px; }
.fill{ font-family:"Noto Sans TC",ui-monospace,monospace; }
.lang{ font-weight:700; }
"""

BADGE_ZH = {
    "b-stop": "需處理",
    "b-lock": "已定案",
    "b-ok": "可用",
    "b-open": "進行中",
}


def badge_zh(text: str):
    cls, _ = en.badge_for(text)
    return cls, BADGE_ZH[cls]


def card_titles(md: str):
    """Return (title, [(heading, body_md)]) — headings kept verbatim in Chinese."""
    return en.split_sections(md)


def zh_doc_page(md: str, page_rel: str = "spec/x.html") -> str:
    md = md.replace("{ASSETS}", en.asset_path("zh-tw/" + page_rel))
    title, sections = card_titles(md)
    cards = []
    for idx, (heading, body_md) in enumerate(sections, start=1):
        rendered = en.md_body(body_md)
        rendered = re.sub(r"(?:\s*<hr>\s*)+$", "", rendered).strip()
        if not rendered or re.fullmatch(r"(<p></p>|<hr>|\s)*", rendered):
            continue
        m = re.match(r"^(\d+[A-Z]?\.?|第\s*\d+\s*節|附錄\s*[A-D])\s*[—–-]\s*(.+)$", heading)
        if m:
            eid, hname = m.group(1).strip(), m.group(2).strip()
        else:
            eid, hname = f"{idx:02d}", heading
        cls, label = badge_zh(heading + " " + body_md[:400])
        cards.append(
            f'<section class="card"><div class="head"><span class="id">{H.escape(eid)}</span>'
            f'<h2>{en.inline(hname)}</h2><span class="badge {cls}">{label}</span></div>'
            f"{rendered}</section>"
        )

    return (
        '<span class="eyebrow">The Fun Guy Chocolate · OEM 製造規範</span>'
        f"<h1>{H.escape(title)}</h1>"
        '<p class="lede">本文件為製造、包裝、檢驗與出貨的管制規範。'
        '<span class="lock">已定案</span> 者不得自行變更；'
        '標示 <span class="fill">[ FILL ]</span> 者由製造廠於簽署前填入。'
        '每一條款均載明查核方式與對應紀錄。</p>'
        f'{"".join(cards)}'
        "<footer>Fungi Socolatae LLC · 以 The Fun Guy Chocolate 名義營運 · 框架 v0.1 · "
        "CC BY 4.0 · 本文件不構成法律、法規或食品安全意見。</footer>"
    )


def zh_shell(active: str, title: str, body: str, prefix: str = "../") -> str:
    """prefix = path back to the site root, e.g. "../" from /zh-tw/spec/x.html."""
    # language switch lands on the SAME document in the other language
    en_href = f"{prefix}{active}"
    groups = {}
    for _s, dst, t, g in DOCS_ZH:
        groups.setdefault(g, []).append((dst, t))

    nav = []
    for gname, items in groups.items():
        kids = "".join(
            f'<li><a href="{prefix}{href}" hreflang="zh-Hant-TW" '
            f'lang="zh-Hant-TW" class="{"on" if href == active else ""}">'
            f"{H.escape(label)}</a></li>"
            for href, label in items
        )
        nav.append(
            f'<div class="grp"><span>{H.escape(gname)}</span>'
            f'<ul class="kids">{kids}</ul></div>'
        )

    return f"""<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#F5F5EF">
<title>{H.escape(title)} — The Fun Guy Chocolate 製造規範</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<style>{en.CSS}{EXTRA_CSS}</style></head><body>
<header class="hd">
  <span class="dot"></span>
  <span class="brand">The Fun Guy Chocolate <span>/ 製造規範</span></span>
  <button class="menu-btn" aria-label="展開目錄"
    onclick="var s=document.querySelector('.side');s.dataset.open=s.dataset.open==='false'?'true':'false'">選單</button>
  <nav class="hd-links">
    <a href="{prefix}index.html" hreflang="zh-Hant-TW" lang="zh-Hant-TW">所有文件</a>
    <a class="lang" href="{en_href}" hreflang="en" lang="en">EN</a>
  </nav>
</header>
<div class="shell">
  <aside class="side" data-open="false">
    <span class="eyebrow">文件目錄</span>
    {"".join(nav)}
    <div class="status"><span class="dot"></span>框架 v0.1 · 草案</div>
  </aside>
  <main>{body}</main>
</div>
</body></html>"""


INDEX_ZH = """<span class="eyebrow">The Fun Guy Chocolate · OEM 製造規範</span>
<h1>巧克力磚如何製造、包裝、檢驗與出貨</h1>
<p class="lede">這是一份讓代工廠能逐條遵循的製造規範。所有數字都是實測值或空白 —
沒有任一個是憑空填寫的。</p>

<div class="metrics">
  <div class="metric"><span class="k">文件</span><span class="v">7</span><span class="s">規範 + 表單</span></div>
  <div class="metric"><span class="k">章節</span><span class="v">74</span><span class="s">製造規範總表</span></div>
  <div class="metric"><span class="k">待填欄位</span><span class="v">154</span><span class="s">由製造廠填寫</span></div>
  <div class="metric"><span class="k">每片重量</span><span class="v">100 g</span><span class="s">128 × 78 × 10 mm ✓</span></div>
  <div class="metric"><span class="k">紙盒</span><span class="v">135×86×13</span><span class="s">mm 外徑 ✓ 可放入</span></div>
</div>

<div class="note"><span class="lab">請先閱讀</span>
<p><strong>本產品標示 85%，使用 <strong>87% 調溫巧克力</strong></strong>（98 g × 0.87 = 85.26 g 可可）。
磚體為 <strong>128 × 78 × 10 mm</strong>、每片 <strong>100 g</strong>，10 格 2 × 5 排列。
<strong>需要 PC（聚碳酸酯）塑膠模具</strong>，依買方提供之模具圖制作。
包裝為薄鋁箔加已印製紙盒。<strong>五款菇類萃取物均由買方提供</strong>，每款一桶；製造廠收料後逐桶秤重記錄。</p></div>

<p class="h2plain">文件</p>
<div class="docs">__CARDS__</div>



<section class="card">
  <div class="head"><span class="id">使用</span><h2>製造廠如何使用本文件</h2>
  <span class="badge b-ok">依序執行</span></div>
  <ol>
    <li>先讀 §1–§3，確認產品識別、用料表與原料規格。</li>
    <li>收料時依 §4 檢驗：<strong>調溫巧克力須驗可可固形物</strong>，萃取物核對批號與檢驗報告。</li>
    <li>依 §6–§7 配料與製作，記錄每一項實際參數。</li>
    <li>依 §8 執行製程管制，依 §9 成品檢驗並放行。</li>
    <li>依 §10–§12 包裝、標示、裝箱。</li>
    <li>依 §16 出貨前檢驗，完成後方可請款。</li>
    <li>§18 簽署前，若任一條款無法達成，<strong>請以書面提出，不要等到首批不良之後</strong>。</li>
  </ol>
  <p><strong>附件：</strong><a href="/funguy-oem/assets/FGC-MOLD-001.dwg" download>下載模具圖 FGC-MOLD-001（DWG）</a> — 開模必須依此圖，不得自行修改模穴尺寸或壓紋。</p>
</section>

<footer>文件採用 CC BY 4.0 — 可自由改作，請註明「The Fun Guy Chocolate OEM 製造規範」。
商業條件與供應商身分不對外公布。<br>本文件不構成法律、法規或食品安全意見。</footer>"""


def main() -> None:
    for src, dst, title, _g in DOCS_ZH:
        path_in = os.path.join(ZH_ROOT, src)
        md = open(path_in, encoding="utf-8").read()
        html = zh_shell(dst, title, zh_doc_page(md, dst), prefix="../")
        path_out = os.path.join(ZH_ROOT, dst)
        os.makedirs(os.path.dirname(path_out), exist_ok=True)
        open(path_out, "w", encoding="utf-8").write(html)
        print(f"zh-tw/{dst:40} {len(html):>8,}")

    cards = "\n".join(
        f'<a class="doc" href="{dst}"><span class="g">{g}</span>'
        f'<span class="t">{H.escape(t)}</span></a>'
        for _s, dst, t, g in DOCS_ZH
    )
    index = zh_shell("index.html", "OEM 製造規範",
                     INDEX_ZH.replace("__CARDS__", cards).replace("{ASSETS}", en.asset_path("zh-tw/index.html")), prefix="")
    open(os.path.join(ZH_ROOT, "index.html"), "w", encoding="utf-8").write(index)
    print(f"{'zh-tw/index.html':45} {len(index):>8,}")


if __name__ == "__main__":
    main()