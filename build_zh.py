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
    ("spec/FGC-MPS-001-decisions-worksheet.md", "spec/decisions-worksheet.html",
     "決策清單", "規範"),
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


def zh_doc_page(md: str) -> str:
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
        '<span class="eyebrow">Fun Guy Chocolate · OEM 製造規範</span>'
        f"<h1>{H.escape(title)}</h1>"
        '<p class="lede">本文件為製造、包裝、檢驗與出貨的管制規範。'
        '標示 <span class="fill">[ FILL ]</span> 者為買方應決定之項目；'
        '標示 <span class="lock">已定案</span> 者不得自行變更。</p>'
        f'{"".join(cards)}'
        "<footer>Fungi Socolatae LLC · 以 Fun Guy Chocolate 名義營運 · 框架 v0.1 · "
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
<title>{H.escape(title)} — Fun Guy Chocolate 製造規範</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<style>{en.CSS}{EXTRA_CSS}</style></head><body>
<header class="hd">
  <span class="dot"></span>
  <span class="brand">Fun Guy Chocolate <span>/ 製造規範</span></span>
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


INDEX_ZH = """<span class="eyebrow">Fun Guy Chocolate · OEM 製造規範</span>
<h1>巧克力磚如何製造、包裝、檢驗與出貨</h1>
<p class="lede">這是一份讓代工廠能逐條遵循的製造規範。所有數字都是實測值或空白 —
沒有任一個是憑空填寫的。</p>

<div class="metrics">
  <div class="metric"><span class="k">文件</span><span class="v">7</span><span class="s">規範 + 表單</span></div>
  <div class="metric"><span class="k">章節</span><span class="v">18</span><span class="s">製造規範總表</span></div>
  <div class="metric"><span class="k">待填欄位</span><span class="v">114</span><span class="s">買方決策</span></div>
  <div class="metric"><span class="k">每片重量</span><span class="v">100 g</span><span class="s">128 × 78 × 10 mm ✓</span></div>
  <div class="metric"><span class="k">紙盒</span><span class="v">135×86×13</span><span class="s">mm 外徑 ✓ 可放入</span></div>
</div>

<div class="note"><span class="lab">請先閱讀</span>
<p><strong>已定案：</strong>標示 85%，使用 <strong>87% 調溫巧克力</strong>（98 g × 0.87
= 85.26 g 可可）。<strong>已確認：</strong>磚體為 <strong>128 × 78 × 10 mm</strong>、
重量 <strong>100 g</strong>；以 3 mm 邊框計算，幾何誤差在 0.1 mm 內。
<strong>已於 11-30 結案：</strong>邊框寬度已實測；包裝後磚體已實際放入紙盒測試通過，
<strong>現有 2,500 個紙盒可用</strong>。
<strong>仍待決定：</strong><strong>PC 模具組數</strong>（須由台中代工廠依實際循環時間回覆，
列入詢價單）、以及<strong>第一批 OEM 生產五款中的幾款</strong>。</p></div>

<p class="h2plain">文件</p>
<div class="docs">__CARDS__</div>

<section class="card">
  <div class="head"><span class="id">原則</span><h2>本規範強制執行的事項</h2>
  <span class="badge b-lock">已定案</span></div>
  <div class="pair">
    <div class="blk true"><span class="lab">劑量就是產品</span>
      <p>沒有載明菌種、使用部位、萃取比例與檢驗方法的毫克數字，不是規格，而是行銷話術。</p></div>
    <div class="blk true"><span class="lab">報告未出，數字不印</span>
      <p>在第三方檢驗報告核發之前，規格書、包裝稿與官網一律標示「檢驗中」。</p></div>
    <div class="blk stop"><span class="lab">目前卡住的地方</span>
      <p>只剩兩件事，而且都要等別人的回答：<strong>代工廠要用幾組 PC 模具</strong>（列入詢價單），
      以及<strong>第一批生產五款中的幾款</strong>（這是我們的決定，且卡住萃取物採購）。</p></div>
  </div>
</section>

<section class="card">
  <div class="head"><span class="id">使用</span><h2>如何使用本文件</h2>
  <span class="badge b-open">進行中</span></div>
  <ol>
    <li>第 0 節已定案（87% 調溫巧克力、標示 85%）— 請確認到貨確實為 87%。</li>
    <li>由上而下填完決策清單 — 它依相依順序排列。</li>
    <li>把製造規範、產品規格書、萃取物規格書與品質協議交給工廠，
        要求他們在報價<em>之前</em>說明無法達成的項目。</li>
    <li>製作並簽署金標樣品，它就是「正確」的定義。</li>
    <li>在代工合約、IP 讓與與金標樣品齊備之前，不支付訂金。</li>
  </ol>
</section>

<footer>文件採用 CC BY 4.0 — 可自由改作，請註明「Fun Guy Chocolate OEM 製造規範」。
商業條件與供應商身分不對外公布。<br>本文件不構成法律、法規或食品安全意見。</footer>"""


def main() -> None:
    for src, dst, title, _g in DOCS_ZH:
        path_in = os.path.join(ZH_ROOT, src)
        md = open(path_in, encoding="utf-8").read()
        html = zh_shell(dst, title, zh_doc_page(md), prefix="../")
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
                     INDEX_ZH.replace("__CARDS__", cards), prefix="")
    open(os.path.join(ZH_ROOT, "index.html"), "w", encoding="utf-8").write(index)
    print(f"{'zh-tw/index.html':45} {len(index):>8,}")


if __name__ == "__main__":
    main()