# FGC-DIM-001 — BAR, MOULD AND PACK DIMENSIONS
**Revision 0.3 · 16 November 2026 · bar dimensions CONFIRMED by buyer; mould is PC, not steel**
Attach this to FGC-MPS-001 as the controlling dimensional data.

---

## 1. MEASURED FACTS AS SUPPLIED BY THE BUYER

| Item | Value | Source |
|---|---|---|
| Carton, external | **135 × 86 × 13 mm** | Buyer measurement |
| Bar, finished — **CONFIRMED** | **128 × 78 × 10 mm** (this is the bar, and the mould is built to it) | Buyer measurement |
| Cavities per bar | **10**, arranged **2 columns × 5 rows** | CAD view |
| Cavity emboss | circular emblem, outer ring + spiral motif | CAD view |
| Bar weight, **confirmed** | **100 g per bar**, 85% dark chocolate + extract mix | Buyer poured a real test bar, 16 Nov 2026 |
| Boxes on hand | **2,500** | Buyer measurement |
| Moulds on hand | **silicone** trial mould (10-cavity) + **PC plastic** production moulds | Buyer |
| Wrap | **thin aluminium foil sheet** (not a printed foil pouch) | Buyer |

**Status of the CAD:** the four-view drawing shows 127.99 × 78.00 mm with a
5.00 mm border and 10.00 mm overall thickness — **that outer profile is the bar**.
The cavity depth is not dimensioned separately on the drawing, which is what
created the earlier confusion: the drawing gives the bar's outer size and its
border, but not the cavity depth as a separate figure. At a 3 mm border the
cavity is 34.5 × 22.0 × 10 mm and the maths closes to 100.2 g (§2.1).

---

## 2. WHAT IS CONFIRMED, AND WHAT STILL NEEDS MEASURING

The silicone trial mould produces **100 g bars**. The CAD, read as a solid block,
seemed to imply 81 g — but that reading was wrong: the missing 24% is the snap
gaps and border, not absent chocolate. See §2.1.

### 2.1 CONFIRMED — 100 g, 128 × 78 × 10 mm, and the arithmetic now agrees

The buyer poured a test bar: **85% dark chocolate plus extract weighs 100 g**, and
**128 × 78 × 10 mm is the bar itself** — the mould is built to that dimension.

**An earlier revision of this sheet claimed 128 × 78 × 10 was the mould plate and
that the bar must be smaller. That was wrong.** It assumed a solid chocolate
block. At a **3 mm** border and a **2 × 5** cavity grid the numbers land exactly:

| Check | Calculation | Result |
|---|---|---|
| Cavity | (78 − 3×3)/2 × (128 − 6×3)/5 | **34.50 × 22.00 × 10 mm** |
| Footprint width | 2 × 34.5 + 3 × 3.0 | **78.0 mm ✓** |
| Footprint length | 5 × 22.0 + 6 × 3.0 | **128.0 mm ✓** |
| Volume per cavity | 34.5 × 22.0 × 10 | 7.59 cm³ |
| Mass per cavity at 1.32 g/cm³ | 7.59 × 1.32 | **10.02 g** |
| **Bar mass** | 10 × 10.02 | **100.2 g ✓** |

The 24% difference between the 99.8 cm³ envelope and the 75.8 cm³ of actual
chocolate is the **snap-line gaps and edge border**, not a smaller bar. Width and
length close to within 0.1 mm, and the weight matches the measured 100 g.

**The border has since been measured by the buyer (30 Nov 2026) — record the
figure below.** The sensitivity is the reason it mattered: 3.0 mm gives 100.2 g,
2.5 mm gives 105.2 g, 3.5 mm gives 95.3 g. A 0.5 mm change moves bar weight by
±5 g, outside the 100 g ± 2 g tolerance. **Write the measured value into the
`[ FILL ]` and check it falls in the 100.2 ± 2 g band; if it does not, the mould
drawing — not the chocolate — is what needs correcting.**

| Border | Cavity | Bar weight |
|---|---|---|
| 2.5 mm | 35.25 × 22.60 × 10 mm | 105.2 g — too heavy |
| **3.0 mm** | **34.50 × 22.00 × 10 mm** | **100.2 g — correct** |

**Measured border (buyer, 30 Nov 2026): `[ FILL: ____ mm ]`** → implied bar weight `[ FILL: ____ g ]`.
| 3.5 mm | 33.75 × 21.40 × 10 mm | 95.3 g — too light |

### 2.2 The carton fit is tight — which is correct, but leaves no room for error

At 128 × 78 mm in a 135 × 86 mm carton the clearance is only
**3.5 mm per side (width)** and **4.0 mm per side (length)**. That is right for a
foil-wrapped bar: enough to slide in, not enough to rattle. **No insert needed —
my earlier "oversized carton" note was based on the wrong bar size and is withdrawn.**

The risk moves to the **height**:

| Board thickness | Internal height (ext. 13 mm) | Bar + foil (10.2 mm) | Clearance |
|---|---|---|---|
| 1.0 mm | 11.0 mm | 10.2 mm | +0.8 mm ✓ |
| 1.2 mm | 10.6 mm | 10.2 mm | +0.4 mm ✓ |
| **1.5 mm** | **10.0 mm** | **10.2 mm** | **−0.2 mm ✗** |
| 2.0 mm | 9.0 mm | 10.2 mm | −1.2 mm ✗ |

Rigid greyboard is usually 1.5–2.0 mm, and on paper the 1.5 mm case does not clear.

> **Tested and resolved (buyer, 30 Nov 2026): the wrapped bar goes into the
> printed carton.** The 2,500 cartons on hand are usable. This removes the height
> risk entirely — but it also means **the actual board caliper should be recorded**
> here, because every future carton reorder must match it. A thinner board on the
> next print run is a different fit, not the same one.

### 2.3 Foil wrap has no machine specified
Thin aluminium sheet is hand-wrap or semi-auto only. It has no seal, so it gives
**no barrier and no tamper evidence** — the carton must carry both. Confirm:
one sheet per bar, folded ends, sticker or heat-seal tab, and who does it (factory
or a separate packer).

### 2.4 The mould is PC plastic, not steel — this changes the production plan

**Buyer confirmed: the mould will be PC (polycarbonate) plastic, not a machined
steel mould.**

That is a legitimate choice for a 10-cavity bar mould — PC is cheap to tool,
transparent (you can see fill and bubbles), and standard for craft chocolate.
But it constrains throughput, and that constraint has not been priced:

| Cycle time (mould → fill → set → demould) | 200 fills for 2,000 bars | Working days (8 h) |
|---|---|---|
| 30 min | 100 h | 12.5 |
| 40 min | 133 h | 16.7 |
| 50 min | 167 h | 20.8 |
| 60 min | 200 h | 25.0 |

> **2,000 bars cannot come off one 10-cavity PC mould in a sensible window.**
> At a realistic 40-minute cycle it is ~17 working days of continuous mould
> occupancy. Either the factory buys **multiple PC mould sets** (cheap — this is
> the point of PC), or the run is split across weeks, or the quantity drops.

### 2.4.1 The three questions to put in the RFQ

The mould count cannot be decided here — only the factory knows its cycle time,
its cooling setup and how many frames it will dedicate. Put these three on the
request for quotation:

1. **Cycle time per mould**, measured on their line for a 100 g, 10-cavity bar —
   minutes from deposit to demould.
2. **How many PC mould sets they will supply** for a 2,000-bar run, and whether
   the moulds are charged per set or amortised into the per-bar price.
3. **Whether the moulds belong to the LLC and leave with us** on termination —
   note the Taichung quotation said the mould may not leave the factory, which
   conflicts with ownership and must be resolved in the OEM agreement before any
   deposit.

Once (1) and (2) come back, the real production calendar and the per-bar tooling
cost both fall out of the same two numbers.

**PC-specific requirements that must be in the spec:**

| Item | Requirement |
|---|---|
| Food contact | **Food-grade PC only**, with a food-contact declaration. No regrind, no unknown recycled PC |
| Temperature limit | PC softens well below steel service temps — **demould and clean within the mould's rated range**; no hot-water wash above the maker's limit |
| Flex life | PC moulds flex to release; record rated cycles and **retire at the maker's limit** (scratched or crazed moulds produce dull bars) |
| Cleaning | No abrasives, no chlorinated sanitisers on PC; document the approved method |
| Storage | Flat, cool, away from heat and sunlight — PC warps and holds warp permanently |
| Quantity | **`[ OPEN: Taichung OEM to answer ]`** — how many sets they will run for a 2,000-bar order. Ask for their **actual cycle time per mould** — the table above is our estimate, not their figure |
| Replacement | Budget per 1,000 bars, so the cost model includes mould attrition |
| Ownership | Moulds paid for by the LLC remain LLC property, marked and returned on termination (unchanged) |

**Weight tolerance consequence:** PC moulds vary slightly more than machined steel
across cavities because they flex. The 100 g ± 2 g acceptance test (§9.1 of
FGC-MPS-001) must be run **across all ten cavities**, not on a pooled sample, and
recorded per cavity on the first batch.

---

## 3. RATING AGAINST THE 2,000-BAR PLAN

| Item | Number | Consequence |
|---|---|---|
| Boxes on hand | 2,500 | 500 spare over a 2,000-bar run — reasonable waste allowance (25%) |
| Boxes vs 5 printed SKUs | 500 per SKU | **Contradicts the FOCUS-only launch decision.** Five printed SKUs at 500 boxes each cannot fill a 2,000-bar run of one recipe |
| Carton vs bar | slack 3.5 / 4.0 mm per side | correct fit; height is the real risk on 1.5 mm board (§2.2) |
| Mould throughput | PC, 10 cavities, ~40 min/cycle | ~17 working days for 2,000 bars on one mould (§2.4) — buy multiple sets |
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
