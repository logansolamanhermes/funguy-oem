#!/usr/bin/env python3
"""Build the public OEM documentation site in the NextStop docs shell style.

Layout modelled on the technical build spec shell already used by the owner:
58px sticky header, left sidebar with expandable groups, content column of
section cards, each with an eyebrow ID, a status badge and paired
"what is true / what stops it" blocks. Space Grotesk + Inter, #F5F5EF paper.

Run:  python3 sync_private.py && python3 build_site.py
"""
import html as H
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{
  --paper:#F5F5EF; --ink:#111513; --muted:#5C635C; --line:#E3E5DF;
  --card:#FFFFFF; --lime:#D8F06B; --lime-ink:#2B3300;
  --warn:#B4232A; --tan:#8A6A21; --tan-bg:#F6EEDA;
  --sans:Inter,"Noto Sans TC","Noto Sans SC",ui-sans-serif,system-ui,-apple-system,"Segoe UI","PingFang HK",sans-serif;
  --display:"Space Grotesk","Noto Sans TC",ui-sans-serif,system-ui,sans-serif;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:82px}
body{background:var(--paper);color:var(--ink);font:16px/1.55 var(--sans);-webkit-font-smoothing:antialiased}

.hd{position:sticky;top:0;z-index:40;height:58px;background:rgba(245,245,239,.94);
 backdrop-filter:saturate(140%) blur(8px);border-bottom:1px solid var(--line);
 display:flex;align-items:center;gap:12px;padding:0 16px}
.dot{width:9px;height:9px;border-radius:50%;background:var(--lime);
 box-shadow:0 0 0 1px rgba(43,51,0,.25);flex:0 0 auto}
.brand{font:700 15px/1 var(--display);letter-spacing:-.01em;white-space:nowrap}
.brand span{color:var(--muted);font-weight:500}
.hd-links{margin-left:auto;display:flex;gap:6px}
.hd-links a{font:600 12px/1 var(--sans);color:var(--ink);text-decoration:none;
 padding:8px 10px;border-radius:6px;border:1px solid transparent;white-space:nowrap}
.hd-links a:hover{background:#fff;border-color:var(--line)}
.menu-btn{display:none;margin-left:auto;background:#fff;border:1px solid var(--line);
 border-radius:6px;padding:8px 11px;font:600 12px/1 var(--sans);cursor:pointer;color:var(--ink)}

.shell{display:grid;grid-template-columns:268px minmax(0,1fr);max-width:1400px;
 margin:0 auto;align-items:start}
.side{position:sticky;top:58px;height:calc(100vh - 58px);overflow-y:auto;
 padding:18px 12px 40px;border-right:1px solid var(--line)}
.eyebrow{font:600 10.5px/1.2 var(--mono);letter-spacing:.14em;text-transform:uppercase;
 color:var(--muted);display:block}
.side .eyebrow{margin:0 0 12px 6px}
.grp{margin-bottom:6px}
.grp>span{display:block;padding:8px 10px;font:600 13.5px/1.3 var(--sans)}
.grp .kids{list-style:none;margin:0 0 8px;padding-left:12px;border-left:1px solid var(--line)}
.grp .kids a{display:block;padding:8px 10px;border-radius:6px;font:500 13px/1.35 var(--sans);
 color:var(--ink);text-decoration:none}
.grp .kids a:hover{background:#fff}
.grp .kids a.on{background:var(--lime);color:var(--lime-ink);font-weight:600}
.side .status{margin:16px 6px 0;display:flex;align-items:center;gap:8px;
 font:500 10.5px/1.3 var(--mono);color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.side .status .dot{width:7px;height:7px;background:#3B7A2F}

main{padding:30px 28px 90px;min-width:0}
.card, .note, .metrics{scroll-margin-top:82px}
h1{font:700 clamp(24px,3.2vw,32px)/1.15 var(--display);letter-spacing:-.02em;margin:10px 0 8px}
.lede{font-size:15.5px;color:var(--muted);max-width:70ch;margin-bottom:22px}

.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(148px,1fr));gap:10px;margin:0 0 24px}
@media(max-width:560px){
  .metrics{grid-template-columns:1fr 1fr}
  .metrics .metric:last-child:nth-child(odd){grid-column:1 / -1}
  .metric .v{font-size:18px}
}
.metric{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 13px}
.metric .k{font:600 9.5px/1.2 var(--mono);letter-spacing:.1em;text-transform:uppercase;
 color:var(--muted);display:block;margin-bottom:6px}
.metric .v{font:700 20px/1.1 var(--display);letter-spacing:-.02em;display:block}
.metric .s{font-size:11.5px;color:var(--muted);display:block;margin-top:4px}

.card{background:var(--card);border:1px solid var(--line);border-radius:12px;
 padding:18px 20px 20px;margin:0 0 14px}
.card>.head{display:grid;grid-template-columns:auto minmax(0,1fr) auto;
 align-items:start;gap:10px 12px;
 padding-bottom:12px;border-bottom:1px solid var(--line);margin-bottom:14px}
.card>.head .id{font:600 10px/1.2 var(--mono);letter-spacing:.12em;text-transform:uppercase;
 color:var(--muted);padding-top:5px;white-space:nowrap;grid-column:1}
.card>.head h2{font:700 18.5px/1.28 var(--display);letter-spacing:-.015em;
 grid-column:2;min-width:0}
.badge{font:700 9px/1 var(--mono);letter-spacing:.09em;text-transform:uppercase;
 padding:6px 8px;border-radius:5px;white-space:nowrap;grid-column:3;justify-self:end}
.b-open{background:var(--tan-bg);color:var(--tan)}
.b-ok{background:#E6F2E0;color:#2F6B27}
.b-stop{background:#FBE7E8;color:var(--warn)}
.b-lock{background:#E4E8FB;color:#243B8F}

.pair{display:grid;gap:10px}
.blk{border-left:3px solid var(--line);padding:2px 0 2px 12px}
.blk .lab{font:600 9.5px/1.3 var(--mono);letter-spacing:.1em;text-transform:uppercase;
 color:var(--muted);display:block;margin-bottom:4px}
.blk.true{border-left-color:#8FBF7A}
.blk.stop{border-left-color:#D98A8E}
.blk.stop p{color:var(--warn)}
.blk p{font-size:14.5px;margin:0}
.blk p+p{margin-top:7px}

.card h3{font:700 14.5px/1.3 var(--display);margin:18px 0 8px;letter-spacing:-.01em}
.card h3:first-child{margin-top:0}
.card h4{font:600 11px/1.3 var(--mono);letter-spacing:.08em;text-transform:uppercase;
 color:var(--muted);margin:16px 0 6px}
.card p{font-size:14.5px;margin:0 0 10px;max-width:78ch}
.card ul,.card ol{margin:0 0 12px 18px}
.card li{font-size:14.5px;margin-bottom:5px}
.card code{font:600 12.5px/1.4 var(--mono);background:#F1F2EC;border:1px solid var(--line);
 padding:1px 5px;border-radius:4px;word-break:break-word}
.card a{color:#1B4DFF;text-decoration:none;border-bottom:1px solid rgba(27,77,255,.3)}
.card blockquote{border-left:3px solid var(--lime);background:#FAFBEF;padding:10px 12px;
 border-radius:0 6px 6px 0;margin:10px 0;font-size:14px}
.card blockquote p{margin:0 0 6px}
.card blockquote p:last-child{margin:0}
.card hr{border:0;border-top:1px solid var(--line);margin:16px 0}

.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:12px 0 4px;
 border:1px solid var(--line);border-radius:8px;background:#FCFCF9}
table{border-collapse:collapse;width:100%;min-width:460px;font-size:13px}
th{background:#F1F2EC;text-align:left;font:700 9.5px/1.3 var(--mono);letter-spacing:.09em;
 text-transform:uppercase;color:var(--muted);padding:9px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
td{padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}
.swipe{font:600 9.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;
 color:var(--muted);margin:6px 0 14px}

.img{max-width:100%;width:auto;height:auto;display:block;border-radius:6px;border:1px solid var(--line);background:#fff}
.card>p>img,.card>img{max-width:640px;margin:14px 0;width:auto}
figure{margin:0}
.fig{display:grid;gap:10px;margin:16px 0}
.fig figcaption{font:500 12px/1.5 var(--mono);color:var(--mute);letter-spacing:.02em}
.gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:18px 0}
@media(max-width:820px){.gallery{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.gallery{grid-template-columns:1fr}}
.gallery figure{display:grid;gap:6px;min-width:0}
.gallery img{width:100%;height:auto;aspect-ratio:1/1;object-fit:contain}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:16px 0}
.gallery figcaption{font:600 12px/1.45 var(--mono);color:#161311;letter-spacing:.01em}
.slot{border:2px dashed #C9C4B4;border-radius:8px;background:#FBFAF4;padding:22px 16px;text-align:center}
.slot strong{display:block;font:700 12px/1.4 var(--mono);letter-spacing:.04em;color:#8A8474;margin-bottom:4px}
.slot span{font:400 12.5px/1.6 Inter,system-ui,sans-serif;color:#8A8474}
fill{background:#FFF6C9;color:#000;box-shadow:0 0 0 1px #E7D27A inset;border-radius:3px;
 padding:1px 4px;font:600 12px/1.4 var(--mono);white-space:normal;word-break:break-word;
 display:inline}
.lock{display:inline-block;font:700 8.5px/1 var(--mono);letter-spacing:.09em;
 text-transform:uppercase;color:#fff;background:#243B8F;padding:3px 5px;border-radius:3px;vertical-align:1px}
.chk{list-style:none;margin-left:0}
.chk li{padding-left:22px;position:relative}
.chk li:before{content:"\\2610";position:absolute;left:0;color:var(--muted)}

.docs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0 0 22px}
@media(max-width:1100px){.docs{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:820px){.docs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.docs{grid-template-columns:1fr}}
.doc{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);
 border-radius:12px;padding:16px 17px;text-decoration:none;color:inherit;min-height:104px}
.doc:hover{border-color:#C9CCC2}
.doc .g{font:600 9px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;
 color:var(--muted);display:block;margin-bottom:8px}
.doc .t{font:700 15.5px/1.3 var(--display);display:block;margin-bottom:5px}
.doc .d{font-size:12.5px;color:var(--muted);display:block;line-height:1.45;margin-top:auto;padding-top:6px}

.note{background:#111513;color:#F5F5EF;border-radius:12px;padding:16px 18px;margin:0 0 20px}
.note .lab{font:700 9.5px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;
 color:var(--lime);display:block;margin-bottom:7px}
.note p{font-size:14px;margin:0;color:rgba(245,245,239,.92);max-width:80ch}
.note code{background:rgba(245,245,239,.14);border:0;color:#fff}

.h2plain{font:700 18px/1.25 var(--display);margin:0 0 12px}
footer{margin-top:30px;padding-top:16px;border-top:1px solid var(--line);
 font:400 12px/1.6 var(--sans);color:var(--muted)}

@media(max-width:900px){
  .shell{grid-template-columns:1fr}
  .side{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);
   padding:12px 14px 16px}
  .side[data-open="false"] .grp{display:none}
  .side[data-open="false"] .status{display:none}
  main{padding:18px 14px 70px}
  .menu-btn{display:block}
  .hd-links{display:none}
  .card{padding:15px 15px 16px}
  .card>.head{grid-template-columns:auto minmax(0,1fr);gap:8px 10px;
   padding-bottom:10px;margin-bottom:12px}
  .card>.head h2{font-size:16.5px;grid-column:2}
  .card>.head .id{padding-top:3px;grid-column:1}
  .badge{grid-column:2;justify-self:start;margin-top:2px}
}
@media(prefers-color-scheme:dark){
  :root{--paper:#111413;--ink:#EDEFEA;--muted:#9AA39A;--line:#242A26;--card:#171B18;
   --tan-bg:#2C2410;--tan:#D9B96A}
  .hd{background:rgba(17,20,19,.94)}
  .hd-links a:hover,.grp .kids a:hover{background:#171B18}
  .grp .kids a.on{background:var(--lime);color:#2B3300}
  .metric,.doc,.card{background:var(--card)}
  .card code{background:#20241F;border-color:var(--line)}
  .tw{background:#141816}
  th{background:#1D221E}
  .card blockquote{background:#1A1F18}
  .note{background:#0B0E0C}
  .blk.stop p{color:#F09AA0}
  .card a{color:#8FB0FF}
}
"""



SITE_BASE = "/funguy-oem/"   # GitHub Pages project path; also correct locally via file://


def asset_path(page_rel: str) -> str:
    """Absolute-from-site-root path to /assets/, valid at any page depth."""
    return SITE_BASE + "assets/"


def inline(s: str) -> str:
    s = H.escape(s)
    s = re.sub(r"\[\s*FILL[^\]]*\]", lambda m: f'<span class="fill">{m.group(0)}</span>', s)
    s = re.sub(r"`([^`]+?)`", lambda m: "<code>" + m.group(1).replace("*", "&#42;") + "</code>", s)
    # links may be absolute (https://...) or relative to the page (../assets/x.dwg)
    # images first: ![alt](src) must be consumed before the link rule
    s = re.sub(r"!\[([^\]]*)\]\(((?:https?://|\.{0,2}/|/)[^)\s]+)\)",
               r'<img src="\2" alt="\1" loading="lazy">', s)
    # links may be absolute (https://), site-root (/path) or relative (../path)
    s = re.sub(r"\[([^\]]+)\]\(((?:https?://|\.{0,2}/)[^)\s]+)\)",
               r'<a href="\2">\1</a>', s)
    # bold: run repeatedly so nested/overlapping spans collapse cleanly
    for _ in range(3):
        new = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        if new == s:
            break
        s = new
    s = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", s)
    # anything left is a stray marker: drop it rather than show asterisks
    s = s.replace("**", "")
    return s.replace("\U0001F512", '<span class="lock">locked</span>')


def _is_sep(row: str) -> bool:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return bool(cells) and all(c and set(c) <= set("-: ") for c in cells)


def md_body(md: str) -> str:
    out, i, lines = [], 0, md.split("\n")
    while i < len(lines):
        st = lines[i].strip()
        # :::gallery / :::slot directives -> raw HTML blocks (the markdown body is
        # escaped, so layout markup cannot be written inline in the source)
        if st.startswith(":::gallery"):
            i += 1
            items, pending = [], None
            while i < len(lines) and not lines[i].strip().startswith(":::"):
                ln = lines[i].strip()
                if ln.startswith("!["):
                    if pending:
                        items.append(pending)
                    pending = [inline(ln), ""]
                elif ln and pending is not None and not pending[1]:
                    pending[1] = inline(ln)
                i += 1
            if pending:
                items.append(pending)
            i += 1
            figs = "".join(
                f"<figure>{img}<figcaption>{cap}</figcaption></figure>"
                for img, cap in items
            )
            out.append('<div class="gallery">' + figs + "</div>")
            continue
        if st.startswith(":::slot"):
            label = st[7:].strip()
            i += 1
            body = []
            while i < len(lines) and not lines[i].strip().startswith(":::"):
                if lines[i].strip():
                    body.append(lines[i].strip())
                i += 1
            i += 1
            out.append(
                f'<div class="slot"><strong>{H.escape(label or "TO BE SUPPLIED")}</strong>'
                f'<span>{inline(" ".join(body))}</span></div>'
            )
            continue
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
            out.append("<hr>"); i += 1; continue
        if st.startswith("#### "):
            out.append(f"<h4>{inline(st[5:])}</h4>"); i += 1; continue
        if st.startswith("### "):
            out.append(f"<h3>{inline(st[4:])}</h3>"); i += 1; continue
        if st.startswith("## "):
            out.append(f"<h3>{inline(st[3:])}</h3>"); i += 1; continue
        if st.startswith("# "):
            i += 1; continue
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
            while i < len(lines):
                cur = lines[i]
                cur_st = cur.strip()
                if cur_st.startswith("- "):
                    items.append(cur_st[2:])
                    i += 1
                    # absorb wrapped continuation lines (indented, not a new bullet)
                    while i < len(lines):
                        nxt = lines[i]
                        nxt_st = nxt.strip()
                        if (not nxt_st or nxt_st.startswith(("- ", "#", "|", ">", "```"))
                                or nxt == "---" or re.match(r"^\d+\.\s", nxt_st)):
                            break
                        if nxt.startswith((" ", "\t")):
                            items[-1] += " " + nxt_st
                            i += 1
                        else:
                            break
                else:
                    break
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s", st):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                items.append(inline(re.sub(r"^\d+\.\s", "", lines[i].strip())))
                i += 1
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
            continue
        buf = [st]; i += 1
        while i < len(lines):
            n = lines[i].strip()
            if (not n or n.startswith(("#", "|", ">", "- ", "```"))
                    or n == "---" or re.match(r"^\d+\.\s", n)):
                break
            buf.append(n); i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)



BRAND_TOKENS = [
    ("FUN GUY CHOCOLATE", "\u0000B1\u0000"),
    ("FUN GUY", "\u0000B2\u0000"),
    ("FUNGI SOCOLATAE", "\u0000B3\u0000"),
]


def sentence_case(s: str) -> str:
    """Lowercase an ALL-CAPS heading, preserving acronyms, IDs, numbers, brands."""
    protected = {}
    for phrase, token in BRAND_TOKENS:
        if phrase in s.upper():
            s = re.sub(phrase.replace(" ", r"\s+"), token, s, flags=re.I)
            protected[token] = phrase.title()
    if not s or sum(1 for c in s if c.isalpha()) < 4:
        return s
    # Judge "is this ALL CAPS?" on the heading proper, ignoring parentheticals
    # such as "(template)" which are legitimately lowercase.
    core = re.sub(r"\([^)]*\)", "", s)
    letters = [c for c in core if c.isalpha()]
    if not letters or sum(1 for c in letters if c.isupper()) / len(letters) < 0.85:
        return s
    keep = {"FC", "OEM", "COA", "CTA", "PDP", "QR", "ISO", "FDA", "HS", "AC", "IPC",
            "NCR", "GRN", "RM", "PO", "IP", "SKU", "DDP", "DAP", "EXW", "FOB", "CIF",
            "FGC", "MPS", "DIM", "RTE", "RH", "TPC", "NMR", "BOM", "LLC", "US", "UK",
            "EU", "CV", "QC", "UV", "R&D", "AQL", "Cd", "Pb", "As", "Hg", "EPE"}
    out, cap_next = [], True
    for tok in s.split(" "):
        stripped = tok.strip("\u2014\u2013-.,:;()")
        if stripped.upper() in keep or any(ch.isdigit() for ch in stripped) or stripped.startswith("#"):
            out.append(tok)
        elif cap_next:
            out.append(tok[:1].upper() + tok[1:].lower())
        else:
            out.append(tok.lower())
        cap_next = tok.endswith(".") or tok.endswith(":") or tok.endswith("\u2014")
    res = " ".join(out)
    res = res[:1].upper() + res[1:] if res else res
    for token, phrase in protected.items():
        res = res.replace(token, phrase)
    # An appendix designator is a single letter and must never be lowercased:
    # "APPENDIX F" -> "Appendix F", not "Appendix f".
    res = re.sub(r"(?i)(appendix\s+)([a-f])\b", lambda m: m.group(1) + m.group(2).upper(), res)
    return res

def split_sections(md: str):
    lines = md.split("\n")
    title, chunks, cur = "", [], None
    for ln in lines:
        s = ln.strip()
        if s.startswith("# ") and not title:
            title = s[2:].strip()
            continue
        if s.startswith("## "):
            if cur:
                chunks.append(cur)
            cur = [s[3:].strip(), []]
            continue
        # A top-level "# " after the document title starts its own card, so a
        # section (and each appendix) keeps its heading instead of losing it
        # into the previous card's body.
        if s.startswith("# ") and title:
            if cur:
                chunks.append(cur)
            cur = [s[2:].strip(), []]
            continue
        if cur is None:
            cur = ["Overview", []]
        cur[1].append(ln)
    if cur:
        chunks.append(cur)
    return title, [(h, "\n".join(b)) for h, b in chunks]


DOCS = [
    ("spec/FGC-MPS-001-master-manufacturing-spec.md", "spec/master-manufacturing-spec.html",
     "Master Manufacturing Specification", "Specification",
     "18 sections: make, pack, test, ship"),
    ("spec/FGC-DIM-001-bar-and-pack-dimensions.md", "spec/dimensions.html",
     "Bar & Pack Dimensions", "Specification",
     "Measured sizes, mould and carton fit"),
    ("forms/FG-PO-001-purchase-order.md", "forms/purchase-order.html",
     "Purchase Order", "Forms", "Order terms with quality attached"),
    ("forms/FG-SPEC-001-product-spec.md", "forms/product-spec.html",
     "Product Specification", "Forms", "FG-SPEC-001, the finished bar"),
    ("forms/FG-SPEC-002-extract-spec.md", "forms/extract-spec.html",
     "Extract Specification", "Forms", "FG-SPEC-002, the mushroom input"),
    ("forms/quality-agreement.md", "forms/quality-agreement.html",
     "Quality Agreement", "Forms", "Standards, testing, acceptance"),
]


def shell(active: str, title: str, body: str, prefix: str) -> str:
    """prefix is the path back to the site root, e.g. "../" for /spec/x.html.

    Every sidebar link is emitted with an explicit language segment so the URL
    itself states which language it serves: /spec/... vs /zh-tw/spec/...
    """
    groups = {}
    for _s, dst, t, g, _d in DOCS:
        groups.setdefault(g, []).append((dst, t))

    def lang_href(dst: str, lang: str, active_page: str) -> str:
        """Root-relative href with the language made explicit."""
        seg = "" if lang == "en" else "zh-tw/"
        return f"{prefix}{seg}{dst}"

    nav = []
    for gname, items in groups.items():
        kids = "".join(
            f'<li><a href="{lang_href(href, "en", active)}" '
            f'hreflang="en" class="{"on" if href == active else ""}">'
            f'{H.escape(label)}</a></li>'
            for href, label in items
        )
        nav.append(f'<div class="grp"><span>{H.escape(gname)}</span>'
                   f'<ul class="kids">{kids}</ul></div>')
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#F5F5EF">
<title>{H.escape(title)} — Fun Guy Chocolate OEM</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="hd">
  <span class="dot"></span>
  <span class="brand">Fun Guy Chocolate <span>/ OEM spec</span></span>
  <button class="menu-btn" aria-label="Toggle contents"
    onclick="var s=document.querySelector('.side');s.dataset.open=s.dataset.open==='false'?'true':'false'">Menu</button>
  <nav class="hd-links">
    <a href="{prefix}index.html" hreflang="en">All documents</a>
    <a class="lang" href="{prefix}zh-tw/{active}" hreflang="zh-Hant-TW" lang="zh-Hant-TW">中文</a>
    <a href="https://funguychocolate.com">funguychocolate.com &nearr;</a>
  </nav>
</header>
<div class="shell">
  <aside class="side" data-open="false">
    <span class="eyebrow">Contents</span>
    {''.join(nav)}
    <div class="status"><span class="dot"></span>Framework v0.1 &middot; draft</div>
  </aside>
  <main>{body}</main>
</div>
</body></html>"""


def badge_for(text: str) -> tuple:
    low = text.lower()
    if any(w in low for w in ("decision", "block", "conflict", "stop", "awaiting")):
        return "b-stop", "action needed"
    if any(w in low for w in ("principle", "rule", "locked", "sign-off")):
        return "b-lock", "locked"
    if any(w in low for w in ("form", "spec", "template")):
        return "b-ok", "ready"
    return "b-open", "in progress"


def doc_page(md: str, page_rel: str = "spec/x.html") -> str:
    md = md.replace("{ASSETS}", asset_path(page_rel))
    title, sections = split_sections(md)
    cards = []
    for idx, (heading, body_md) in enumerate(sections, start=1):
        rendered = md_body(body_md)
        rendered = re.sub(r"(?:\s*<hr>\s*)+$", "", rendered).strip()
        if not rendered or re.fullmatch(r"(<p></p>|<hr>|\s)*", rendered):
            continue
        m = re.match(r"^(\d+[A-Z]?\.?|SECTION \d+|\u26a0 SECTION \d+|PART \d+|APPENDIX [A-D])"
                     r"\s*[\u2014\u2013-]\s*(.+)$", heading, re.I)
        if m:
            eid, hname = m.group(1).strip(), m.group(2).strip()
        else:
            eid, hname = f"{idx:02d}", heading
        cls, label = badge_for(heading + " " + body_md[:400])
        cards.append(
            f'<section class="card"><div class="head"><span class="id">{H.escape(eid)}</span>'
            f'<h2>{inline(sentence_case(hname))}</h2><span class="badge {cls}">{label}</span></div>'
            f'{rendered}</section>'
        )
    body = (f'<span class="eyebrow">Fun Guy Chocolate &middot; OEM specification</span>'
            f'<h1>{H.escape(title)}</h1>'
            f'<p class="lede">Controlling document for manufacturing, packing, testing and shipping. '
            f'<span class="lock">Locked</span> items are non-negotiable; '
            f'<span class="fill">[ FILL ]</span> fields are completed by the factory '
            f'before signing. Every clause carries a named check and a named record.</p>'
            f'{"".join(cards)}'
            f'<footer>Fungi Socolatae LLC &middot; trading as Fun Guy Chocolate &middot; '
            f'framework v0.1 &middot; CC BY 4.0 &middot; Not legal, regulatory or food-safety advice.</footer>')
    return body


INDEX_BODY = """<span class="eyebrow">Fun Guy Chocolate &middot; OEM specification</span>
<h1>How the bar is made, packed, tested and shipped</h1>
<p class="lede">A manufacturing specification written so a contract manufacturer can
follow it line by line. Every number here is either measured or blank &mdash;
nothing is invented.</p>

<div class="metrics">
  <div class="metric"><span class="k">Documents</span><span class="v">7</span><span class="s">spec + forms</span></div>
  <div class="metric"><span class="k">Sections</span><span class="v">18</span><span class="s">master spec</span></div>
  <div class="metric"><span class="k">Open fields</span><span class="v">114</span><span class="s">buyer decisions</span></div>
  <div class="metric"><span class="k">Bar</span><span class="v">100 g</span><span class="s">128 &times; 78 &times; 10 mm ✓</span></div>
  <div class="metric"><span class="k">Carton</span><span class="v">135&times;86&times;13</span><span class="s">mm external ✓ fits</span></div>
</div>

<div class="note"><span class="lab">Read this first</span>
<p><strong>This product is labelled 85%, on 87% couverture</strong> (98 g &times; 0.87 =
85.26 g cacao). The bar is <strong>128 &times; 78 &times; 10 mm</strong>, <strong>100 g</strong>,
10 squares in a 2 &times; 5 grid. <strong>PC (polycarbonate) moulds are required</strong>,
made to the buyer's drawing. Wrap is thin aluminium foil into a printed carton.
<strong>The lion's mane extract is supplied by the buyer</strong> — weigh and record on receipt.</p></div>

<p class="h2plain">Documents</p>
<div class="docs">__CARDS__</div>



<section class="card">
  <div class="head"><span class="id">Using</span><h2>How the factory uses this document</h2>
  <span class="badge b-ok">In order</span></div>
  <ol>
    <li>Read §1–§3 first: product identity, bill of materials, ingredient specifications.</li>
    <li>On receipt, test per §4 — <strong>verify the couverture's cocoa solids</strong>, and check the extract's lot number against its COA.</li>
    <li>Make per §6–§7, recording every actual parameter.</li>
    <li>Control the process per §8; test and release per §9.</li>
    <li>Pack, label and case per §10–§12.</li>
    <li>Run the pre-shipment check per §16. Payment is released after it passes.</li>
    <li>Before signing §18, raise anything you cannot meet <strong>in writing, before the first bad batch — not after</strong>.</li>
  </ol>
  <p><strong>Attachment:</strong> <a href="/funguy-oem/assets/FGC-MOLD-001.dwg" download>Download mould drawing FGC-MOLD-001 (DWG)</a> — tooling must follow this drawing; cavity size and emboss may not be altered.</p>
</section>

<footer>Documentation CC BY 4.0 &mdash; adapt freely, credit &ldquo;Fun Guy Chocolate OEM
Specification&rdquo;. Commercial terms and supplier identities are not published.<br>
Not legal, regulatory or food-safety advice.</footer>"""


def main() -> None:
    for src, dst, title, _g, _d in DOCS:
        md = open(os.path.join(HERE, src), encoding="utf-8").read()
        html = shell(dst, title, doc_page(md, dst), prefix="../")
        path = os.path.join(HERE, dst)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(html)
        print(f"{dst:44} {len(html):>8,}")

    cards = "\n".join(
        f'<a class="doc" href="{dst}"><span class="g">{g}</span>'
        f'<span class="t">{H.escape(t)}</span><span class="d">{H.escape(d)}</span></a>'
        for _s, dst, t, g, d in DOCS
    )
    index = shell("index.html", "OEM Manufacturing Specification",
                  INDEX_BODY.replace("__CARDS__", cards).replace("{ASSETS}", asset_path("index.html")), prefix="")
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(index)
    print(f"{'index.html':44} {len(index):>8,}")


if __name__ == "__main__":
    main()
