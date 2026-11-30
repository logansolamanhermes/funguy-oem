# FGC-DIM-001 — BAR, MOULD AND PACK DIMENSIONS
**Revision 0.2 · 16 November 2026 · weight CONFIRMED by factory-tested mould; footprint still to measure**
Attach this to FGC-MPS-001 as the controlling dimensional data.

---

## 1. MEASURED FACTS AS SUPPLIED BY THE BUYER

| Item | Value | Source |
|---|---|---|
| Carton, external | **135 × 86 × 13 mm** | Buyer measurement |
| Bar, finished | **128 × 78 × 10 mm** | Buyer measurement |
| Cavities per bar | **10**, arranged **2 columns × 5 rows** | CAD view |
| Cavity emboss | circular emblem, outer ring + spiral motif | CAD view |
| Bar weight, **confirmed** | **100 g per bar**, 85% dark chocolate + extract mix | Buyer poured a real test bar, 16 Nov 2026 |
| Boxes on hand | **2,500** | Buyer measurement |
| Moulds on hand | **silicone**, 10-cavity, bar weighed at ~100 g | Buyer |
| Wrap | **thin aluminium foil sheet** (not a printed foil pouch) | Buyer |

**Status of the CAD:** the four-view drawing shows an outer plate of
127.99 × 78.00 mm with a 5.00 mm border and 10.00 mm overall thickness. **The
cavity depth is not dimensioned separately from the plate thickness** — the
10.00 mm is the plate, and the cavities are milled into it.

---

## 2. THREE ARITHMETIC CONFLICTS TO RESOLVE BEFORE STEEL IS CUT

The silicone mould produced ~100 g bars. The CAD, as drawn, does not.

### 2.1 RESOLVED — 100 g confirmed, and that tells us what 128 × 78 × 10 is

The buyer poured a test bar: **85% dark chocolate plus the extract mix weighs
100 g in the silicone mould.** Weight is settled. No arithmetic dispute remains.

But the arithmetic now explains the CAD. 100 g of dark chocolate at a density of
~1.32 g/cm³ occupies **75.8 cm³**. The plate envelope of 128 × 78 × 10 mm is
**99.8 cm³** — so the chocolate fills only **76%** of it.

> **Therefore 128 × 78 × 10 mm is the silicone plate, not the bar.** The bar
> itself is smaller than its plate: roughly **72 × 122 mm at ~10 mm deep** if the
> borders are 3 mm, or **68 × 118 mm at ~12 mm deep** if the borders are 5 mm.

| Border | Cavity | Chocolate footprint | Depth needed for 100 g |
|---|---|---|---|
| 3 mm | 34.5 × 22.0 mm | ~72 × 122 mm | 9.98 mm |
| 4 mm | 33.0 × 20.8 mm | ~70 × 120 mm | 11.04 mm |
| 5 mm | 31.5 × 19.6 mm | ~68 × 118 mm | 12.27 mm |

**Two consequences:**

1. **The carton is probably oversized.** A ~110 × 69 mm bar in a 135 × 86 mm
   carton leaves **12.5 mm** of slack per side (X) and **8.5 mm** (Y). A bar that
   rattles is a broken bar in transit and a cheap-feeling unboxing. Either the
   carton needs an insert/内衬, or it is too big.
2. **The dimension to send the mould maker and the carton printer is the
   CHOCOLATE FOOTPRINT**, not the plate. Measure a real bar with callipers —
   length, width, thickness — and one square. That number is currently unknown.

> **Action:** measure the test bar and record it here. Until then the CAD, the
> carton fit and the foil length are all being specified off the wrong number.

### 2.2 The box may not close over the wrapped bar
The bar's *thickness* is not 10 mm — 10 mm is the plate. If a 100 g bar is
~10 mm deep it is only because the borders are ~3 mm. Measure it. Assuming a
10.2 mm wrapped bar:

| Board | Internal height | Bar + foil (10.2 mm) | Clearance |
|---|---|---|---|
| 1.0 mm | 11.0 mm | 10.2 mm | +0.8 mm ✓ |
| 1.2 mm | 10.6 mm | 10.2 mm | +0.4 mm ✓ |
| **1.5 mm** | **10.0 mm** | **10.2 mm** | **−0.2 mm ✗** |
| 2.0 mm | 9.0 mm | 10.2 mm | −1.2 mm ✗ |

Rigid greyboard is usually 1.5–2.0 mm. If the carton is 1.5 mm board and the bar
really is 10 mm thick, the bar **cannot sit inside once foil-wrapped**. But if a
measured bar comes in at 9 mm, the same carton works on 1.5 mm board.
**Test one wrapped bar in one real carton before the run** — this is a ten-minute
test that decides whether 2,500 cartons are usable.

### 2.3 Foil wrap has no machine specified
Thin aluminium sheet is hand-wrap or semi-auto only. It has no seal, so it gives
**no barrier and no tamper evidence** — the carton must carry both. Confirm:
one sheet per bar, folded ends, sticker or heat-seal tab, and who does it (factory
or a separate packer).

---

## 3. RATING AGAINST THE 2,000-BAR PLAN

| Item | Number | Consequence |
|---|---|---|
| Boxes on hand | 2,500 | 500 spare over a 2,000-bar run — reasonable waste allowance (25%) |
| Boxes vs 5 printed SKUs | 500 per SKU | **Contradicts the FOCUS-only launch decision.** Five printed SKUs at 500 boxes each cannot fill a 2,000-bar run of one recipe |
| Carton size vs bar size | slack 12.5 / 8.5 mm per side if the bar is ~110 × 69 | oversized unless an insert is added (§2.1) |
| Bar weight | ~100 g | Matches the spec's 100 g net weight ✓ |
| Squares | 10 | Matches spec ✓ |
| Extract per bar | 2.0 g | Consistent with measured 100 g after mixing ✓ |

> **The SKU question needs an answer now.** 2,500 cartons already printed across
> five SKUs means the "one recipe, five packagings" plan has become "five
> recipes, 500 each" — which reverses internal reference §1 and multiplies COA, extract
> and label work by five. If the cartons are printed per SKU, the run is
> committed to five formulations.

---

## 4. WHAT TO SEND THE FACTORY WITH THIS SHEET

1. This sheet, as FGC-DIM-001, referenced from the PO and the MPS §10.
2. The CAD file plus **a dimensioned cavity detail** showing depth separately.
3. The **measured silicone bar**: weight, dimensions, and a photograph with
   callipers.
4. One wrapped bar inside one real carton, photographed closed.
5. Written confirmation of carton board thickness and internal dimensions.

## Sources
- Buyer-supplied CAD four-view (16 Nov 2026) and measured values (16 Nov 2026).
- FGC-MPS-001 §§2, 9, 10; internal reference §1 (one-recipe decision).
