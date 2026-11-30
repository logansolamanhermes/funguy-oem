# FGC-DIM-001 — BAR, MOULD AND PACK DIMENSIONS
**Revision 0.1 · 16 November 2026 · Buyer-measured, not yet factory-confirmed**
Attach this to FGC-MPS-001 as the controlling dimensional data.

---

## 1. MEASURED FACTS AS SUPPLIED BY THE BUYER

| Item | Value | Source |
|---|---|---|
| Carton, external | **135 × 86 × 13 mm** | Buyer measurement |
| Bar, finished | **128 × 78 × 10 mm** | Buyer measurement |
| Cavities per bar | **10**, arranged **2 columns × 5 rows** | CAD view |
| Cavity emboss | circular emblem, outer ring + spiral motif | CAD view |
| Bar weight, measured | **~100 g** per bar after extract mixing | Buyer, silicone mould trial |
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

### 2.1 The CAD yields ~81 g, not 100 g
At a 5.00 mm border the cavities are roughly 31.5 × 19.6 mm. At 10 mm deep and a
dark-chocolate density of ~1.32 g/cm³, each cavity holds **~8.15 g**, so a bar is
**~81 g** — not the ~100 g measured in silicone.

| Border | Cavity | Volume | Per cavity | Per bar |
|---|---|---|---|---|
| 3.0 mm | 34.5 × 22.0 × 10 | 7.59 cm³ | 10.02 g | **100 g** ✓ |
| 5.0 mm | 31.5 × 19.6 × 10 | 6.17 cm³ | 8.15 g | **81 g** ✗ |

> **Implication:** a steel mould cut to this CAD produces ~81 g bars in a carton
> printed "100 g". That is a false net-weight statement and a labelling offence.
> Either the border must shrink to **~3 mm**, the depth must increase to
> **~12.3 mm** at a 5 mm border, or the declared net weight must change.
> **Confirm the silicone mould's actual cavity dimensions before releasing CAD
> to the mould maker.** The silicone evidence (100 g) beats the drawing.

### 2.2 The box may not close over the wrapped bar
External height 13 mm minus two board thicknesses:

| Board | Internal height | Bar + foil (10.2 mm) | Clearance |
|---|---|---|---|
| 1.0 mm | 11.0 mm | 10.2 mm | +0.8 mm ✓ |
| 1.2 mm | 10.6 mm | 10.2 mm | +0.4 mm ✓ |
| **1.5 mm** | **10.0 mm** | **10.2 mm** | **−0.2 mm ✗** |
| 2.0 mm | 9.0 mm | 10.2 mm | −1.2 mm ✗ |

Rigid greyboard is usually 1.5–2.0 mm. If the carton is 1.5 mm board, the bar
**physically cannot sit inside once foil-wrapped**. Three options: reduce bar
thickness to 9 mm, specify 1.2 mm board, or increase carton external height to
~14.5 mm. **Test one wrapped bar in one real carton before the run.**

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
