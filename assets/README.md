# Mould drawing FGC-MOLD-001

Place the buyer's DWG here as **FGC-MOLD-001.dwg**.

The spec links to `../assets/FGC-MOLD-001.dwg` from both /spec/ and /zh-tw/spec/.
As soon as this file exists and is pushed, the download link on both index pages
and in the master spec §2 works — no rebuild needed, GitHub Pages serves it
directly.

Why the drawing lives here rather than being redrawn: the cavity border decides
bar weight (3.0 mm -> 100.2 g, 2.5 mm -> 105.2 g, 3.5 mm -> 95.3 g), so the
factory must tool to the buyer's actual geometry, not to a description of it.
