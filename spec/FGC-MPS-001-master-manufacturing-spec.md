# MASTER MANUFACTURING SPECIFICATION
## FUN GUY CHOCOLATE — THE BAR
**Document:** FGC-MPS-001 · **Revision:** 0.1 DRAFT · **Date:** 16 November 2026
**Buyer:** Fungi Socolatae LLC (Wyoming, US) · **Brand:** Fun Guy Chocolate
**Manufacturer:** `[ FILL: contracting factory legal name and address ]` — this specification is written for **any** OEM factory engaged by Fungi Socolatae LLC, not a specific site
**Production context (30 Nov 2026):** **five SKUs x 500 units = 2,500 bars**, matched exactly to the **2,500 printed cartons on hand**; **bar 128 × 78 × 10 mm confirmed, 100 g confirmed by test pour**; **PC plastic moulds are required**; **87% couverture, label 85%**; wrap is thin aluminium foil. **The five printed cartons and the five extracts are supplied by the buyer.**

**Status:** FRAMEWORK — fields marked `[ FILL ]` must be completed and signed before production. Fields marked `🔒` are locked decisions and must not be changed without a written revision.

---

## HOW TO USE THIS DOCUMENT

This is the single controlling specification for the bar. If a downstream
document (purchase order, artwork, COA) contradicts it, **this document wins**
unless it has been formally revised.

- The factory **must** implement every clause. It does not improvise.
- 🔒 marks a fixed requirement. It may not be substituted or omitted.
- `[ FILL ]` marks a field the factory completes before signing: equipment model,
  measured parameter, lot number. These are not open questions.
- Every table with an acceptance criterion is a **release gate**. Product that
  fails is not shipped; see §14.
- The factory signs §18 to confirm it can meet every line. **Any line it cannot
  meet must be stated in writing before the quotation is finalised**, not after
  the first batch fails.

**Revision control:** any change to a 🔒 clause requires a new revision number,
Buyer signature, and written acknowledgement from the factory. Verbal agreement
is void. See §17.

---

## HOW THIS DOCUMENT IS STRUCTURED

This specification is written as a **process document**, not a recipe. Each
controlled process is defined by six elements: its inputs, its outputs, the
sequence of activities, the interfaces where it hands off, the owner who is
accountable, and the measures that prove it worked.

| Element | Where it is defined |
|---|---|
| Inputs (with source and acceptance condition) | §3 raw materials, §4 receiving |
| Outputs (with receiver and acceptance standard) | §9 QC & release, §10 packaging |
| Sequence and interaction | §6 formulation → §7 process → §8 IPC → §9 → §10–§12 |
| Interfaces and hand-offs | §4 in, §16 out, §8 between stages |
| Owner and authority | §0.2 roles, §14 stop rule |
| Measures and limits | §8 IPC, §9 acceptance criteria, §14 NCR |

**Plan–Do–Check–Act.** §1–§7 is Plan and Do; §8–§9 and §13 are Check; §14–§17
are Act. A clause that states a requirement without a named check and a named
record is an incomplete clause — the record is what proves the clause was met.

## 0.1 SCOPE AND EXCLUSIONS

**In scope:** manufacture, in-process control, finished-product testing, primary
and secondary packaging, labelling, cartoning and release-to-ship of the 100 g
The Fun Guy Chocolate bar at a contract manufacturer, and the factory's role in
export documentation.

**Out of scope, and why:**

| Excluded | Reason |
|---|---|
| Product design and formulation | Fixed by the Buyer; the factory does not develop the recipe |
| Supplier approval of the extract | The extract is Buyer-supplied (§3.2) |
| Import clearance and in-market distribution | Buyer's responsibility (§16.7) |
| Retail shelf-life monitoring after delivery | Buyer's responsibility |
| Allergen risk assessment for the factory's *other* products | Factory's own QMS obligation; this spec covers only cross-contact onto this product |

## 0.2 ROLES, RESPONSIBILITY AND AUTHORITY

Separation of *perform* and *verify* is required. The person who performs a step
may not be the only person who verifies it.

| Role | Accountable for | May stop production? | May release product? |
|---|---|---|---|
| **Buyer — Quality** (Fungi Socolatae LLC) | specification, acceptance, concession, COA review | Yes — may reject any consignment | **Yes — final release authority** |
| **Factory — Production Manager** | schedule, batch execution, records | Yes | No |
| **Factory — QA/QC** | IPC, sampling, finished testing, NCR raising | **Yes — must stop on any IPC failure** | No — recommends only |
| **Factory — Operator** | executes the step, records the actual value | **Yes — must stop and call QA on any visible deviation** | No |
| **Factory — Site Manager** | signs §18, answers for the whole document | Yes | No |
| **Third-party laboratory** | the named tests in §9.2 | n/a | No — reports results only |

**Stop rule.** Any person in the table above may stop the line for a safety,
allergen, foreign-matter or label-integrity concern, without seeking permission
first. Material produced before the stop is quarantined under §14 until QA
dispositions it. **No one may override a stop except Factory QA and the Buyer
jointly, in writing.**

---

## 0.0 WHO THIS DOCUMENT IS FOR

**This is a universal specification.** It is written so that **any** OEM factory
that Fungi Socolatae LLC engages — in Taiwan, elsewhere in Asia, Europe or North
America — can make this chocolate to the same standard without site-specific
knowledge. Nothing in it depends on a particular building, machine brand or
supplier.

Three consequences follow, and the factory should understand them before pricing:

| Consequence | What it means |
|---|---|
| Site-specific values are blank | Fields marked `[ FILL ]` are things only the *contracting* factory knows — its equipment, its measured parameters, its local tax, its port. They are not negotiable requirements; they are the factory's own disclosure |
| The process is fixed, the equipment is not | Temper curve, deposit weight, cooling and acceptance criteria are the requirements. Whether you reach them with a continuous temperer or a bowl is your choice, provided the recorded curve and the finished bar meet §7 and §9 |
| Location changes the paperwork, not the product | Country of origin, export documents, tax and incoterm vary by site. The bar, the extract dose, the carton and the acceptance criteria do not |

**If a clause cannot be met at your site, say so in writing before the quotation
is priced** (§18). A requirement quietly missed is a rejected consignment.

---

# SECTION 0 — LABEL 85%, ON 87% COUVERTURE

**This product is labelled 85%. The couverture must be 87% cocoa solids.**

| Check | Calculation | Result |
|---|---|---|
| Cocoa from couverture | 98 g × 0.87 | **85.26 g** |
| Total bar | 100 g | — |
| **Finished cacao** | 85.26 / 100 | **85.3% → label 85%** |

**Three things the factory must comply with:**

| Item | Requirement |
|---|---|
| Couverture specification | **87% cocoa solids ±0.5**, cocoa butter only, **no cocoa butter substitute** |
| Finished cacao | COA must read **85.0–85.6%**; anything below 85.0% cannot be released |
| Receiving test | **Test the couverture's cocoa solids on arrival** — not the finished bar alone |

> **Why test on arrival:** if the couverture delivers at 86.4% instead of 87%, the
> finished bar is 84.7% — below the declared figure, and the whole batch cannot be
> released. That has to be caught before any bars are deposited, not after.

---

# 1. PRODUCT IDENTITY

| Field | Requirement |
|---|---|
| Product family (internal) | FGC-BAR-100 (base bar, five SKUs) |
| Commercial names | **Five SKUs — see §1A.** All are the same base bar at 85% dark chocolate; only the Buyer-supplied extract and the carton differ |
| Description | Moulded dark chocolate bar, 10 squares, with a Buyer-supplied functional mushroom extract at 2% |
| Format | **100 g net — CONFIRMED by test pour** · 10 snap-apart squares (~10 g each) · **bar 128 × 78 × 10 mm — CONFIRMED** · carton 135 × 86 × 13 mm (FGC-DIM-001) |
| Intended use | General adult consumption as a confectionery bar. **Not a medical food, supplement, or meal replacement.** No structure/function or disease claims on pack or site |
| Target consumer | Adult, 18+ · no medical claims |
| Shelf life | `[ FILL: ___ months ]` at ≤24 °C / ≤60% RH |
| Storage | Cool, dry, odour-free, away from light; **never above 24 °C** |
| Carton | 135 × 86 × 13 mm external, board thickness **[ FILL: confirm — see FGC-DIM-001 §2.2 ]** |
| Wrap | **thin aluminium foil sheet**, hand or semi-auto, no seal (see FGC-DIM-001 §2.3) |
| Country of manufacture | `[ FILL: country of the factory performing this run ]` — must appear on the pack and the Certificate of Origin |
| HS code | `[ FILL: 1806.xx.xx ]` — confirm with customs broker |
| Mode of sale | DTC e-commerce + wholesale, one unit per carton |
| Allergen status | **Contains: soy (lecithin).** May contain: `[ FILL: tree nuts / milk — confirm from the couverture's "may contain" statement ]`. See §2A.2 |
| Regulatory basis | US FDA 21 CFR 101 (labelling), FDA Food Traceability Rule where applicable, FSMA preventive controls; EU 1169/2011 if sold in the EU; Codex STAN 87-1981 for chocolate composition. **Target market for this run: `[ FILL: US / TW / EU ]`** |

---

# 1A. THE FIVE SKUs — 500 UNITS EACH

**This run is five SKUs at 500 units each = 2,500 bars total.** The 2,500 printed
cartons on hand are consumed exactly, with no waste and no shortfall.

**Everything except the extract and the carton is identical across the five.**
Same base couverture, same 98 g + 2 g formula, same 100 g bar, same dimensions,
same mould, same foil, same process, same acceptance criteria. That identity is
deliberate — it means one process validation, one nutrition panel and one
in-process control regime cover all five SKUs. **The factory must not vary the
process between SKUs.**

| # | SKU | Extract (Buyer-supplied) | Botanical name | Quantity | Carton colour | Spine text |
|---|---|---|---|---|---|---|
| 1 | **Body Guard** | Chaga | *Inonotus obliquus* | 500 | Dark green | `85% CHOCOLATE · CHAGA · SYSTEMIC DEFENSE` |
| 2 | **Brain Booster** | Lion's mane | *Hericium erinaceus* | 500 | Black | `85% CHOCOLATE · LION'S MANE · COGNITIVE CLARITY` |
| 3 | **Chill Shield** | Reishi | *Ganoderma lucidum* | 500 | Dark brown + purple/green | `85% CHOCOLATE · REISHI · CORTISOL REGULATION` |
| 4 | **Energy Spark** | Cordyceps flower | *Cordyceps militaris* | 500 | Dark brown + teal/green | `85% CHOCOLATE · CORDYCEPS · PHYSICAL OUTPUT` |
| 5 | **Lady Glow** | Bamboo fungus | *Dictyophora indusiata* | 500 | Dark brown + green/teal | `85% CHOCOLATE · BAMBOO FUNGUS · RADIANCE & VITALITY` |
| | **Total** | | | **2,500** | | |

## 1A.1 What this changes for the factory

| Item | Requirement |
|---|---|
| Batch structure | **Five separate batches of 500**, not one batch of 2,500. Each batch gets its own batch record and its own finished-product COA |
| Extract handling | **Five different extracts, five different drums.** Each drum is labelled with its SKU. A drum may not be used for a SKU other than the one it was issued for |
| Changeover | Full line clean-down between SKUs (dry clean, no shared residue). Record the changeover |
| Carton | Each SKU has its own printed carton. **Wrong-carton is the highest-risk defect in this run** — a Brain Booster bar in a Body Guard box is a labelling failure and an allergen/claims problem |
| Labelling | Each SKU's carton carries its own ingredient declaration naming its own fungus. See §11 |
| Sequencing | Run SKUs one at a time to completion, do not interleave. Finish cartoning SKU 1 before starting SKU 2 |
| COA | One COA per SKU per batch — five in total for this run |

## 1A.2 What does NOT change

- The base formula (98 g couverture + 2 g extract) is identical for all five.
- Bar weight, dimensions, square count, emboss and mould are identical.
- The process, temper curve, cooling and acceptance criteria are identical.
- **The nutrition panel is identical for all five** — the extract is 2% of mass
  and each extract is a mushroom powder of similar composition, so a single
  lab-verified panel serves every SKU. Confirm this with the lab on the first
  batch; if the lab reports a material difference per SKU, separate panels are
  required and the Buyer must be told before the remaining SKUs are packed.
- Allergen status is identical: contains soy (lecithin), subject to the
  couverture's own "may contain" statement.

## 1A.3 Sequencing recommendation

Run in the order that puts the **most colour-distinct cartons furthest apart**,
so a carton mis-pick is visible on the line rather than discovered at retail:

1. Body Guard (dark green)
2. Brain Booster (black)
3. Energy Spark (dark brown + teal)
4. Chill Shield (dark brown + purple)
5. Lady Glow (dark brown + green)

Keep only the current SKU's cartons at the packing station. Cartons for the next
SKU stay sealed and palletised until the previous SKU is complete and counted out.

---

# 2. BILL OF MATERIALS — PER 100 g BAR (🔒)

| # | Component | Mass/bar | % | Specification ref | Supplier |
|---|---|---|---|---|---|
| 1 | Dark couverture **87% cocoa solids**, cocoa butter only | 98.0 g | 98.0% | RM-01 | `[ FILL: Cacao Barry / Callebaut / Valrhona + product code ]` |
| 2 | **Functional mushroom extract — one of five, per SKU (§1A):** chaga, lion's mane, reishi, cordyceps flower or bamboo fungus. 8:1 dual extract, 100% fruiting body, milled <30 µm | 2.0 g | 2.0% | RM-02a–e | **Supplied by the buyer** |
| 3 | Cocoa butter (added for viscosity) | 1.5 g | 1.5% | RM-03 | `[ FILL ]` |
| 4 | Soy lecithin (emulsifier) | 0.3 g | 0.3% | RM-04 | `[ FILL ]` |
| 5 | Vanilla `[ FILL: extract / powder / none ]` | `[ FILL: ___ g ]` | `[ FILL ]` | RM-05 | `[ FILL ]` |

**Scale-up — this run is five batches of 500 bars (2,500 total):**

| Component | Per bar | Per SKU (500) | Five SKUs (2,500) | + loss `[ FILL: ___% ]` |
|---|---|---|---|---|
| Couverture 87% | 98.0 g | 49.0 kg | **245.0 kg** | `[ FILL ]` kg |
| Cocoa butter | 1.5 g | 0.75 kg | 3.75 kg | `[ FILL ]` kg |
| Lecithin | 0.3 g | 0.15 kg | 0.75 kg | `[ FILL ]` kg |
| **Extract** | 2.0 g | **1.0 kg per SKU** | **5.0 kg total, split 1 kg per SKU** | supplied by Buyer |

> **The extract is split five ways, one drum per SKU.** Total is 5 kg, not 4 kg —
> five batches of 500, each needing 1.0 kg. Each drum must be labelled with its
> SKU before it reaches the line. A drum must never be used across two SKUs.
>
> **Couverture is the one material bought in bulk for all five SKUs** (245 kg at
> target). It is the same specification for every SKU, so a single purchase order
> covers the run.

> **Mould / tooling — 10-cavity, **2 × 5** grid, **bar 128 × 78 × 10 mm**, 3 mm nominal
> border (34.5 × 22.0 × 10 mm cavities), circular emblem emboss. **PC (polycarbonate)
> plastic moulds are required.** A test pour of 87% couverture + extract weighs
> **100 g per bar**.
>
> **Drawing:** [Download FGC-MOLD-001 (DWG)]({ASSETS}FGC-MOLD-001.dwg) — tooling must
> follow this drawing. Cavity size, border width and emboss may not be altered.
>
> PC requirements: food-grade only with a food-contact declaration; observe the
> mould's rated temperature; record and retire at the rated cycle limit; no abrasive
> or chlorinated cleaning; store flat and cool, away from heat and sunlight.
> Mould ownership: LLC property, marked, returned on termination.
>
> **The extract is supplied by the buyer — five drums, one per SKU.** 5 kg total
> is the theoretical requirement for this run (1 kg per 500-bar batch); the buyer
> ships more to cover loss and retention samples. Extract is the highest
> unit-cost item — any over-draw must be weighed and recorded, and the remainder
> returned in its original drum. **Each drum is labelled with its SKU and may not
> be used for another.**

---

# 1B. VISUAL REFERENCE — WHAT IT SHOULD LOOK LIKE

Photographs and drawings are part of the specification, not decoration. Where an
image and the written text disagree, **the text governs** — but a bar that does
not resemble these images is a nonconformance under §9.3 regardless of what the
numbers say.

## 1B.1 The bar — mould geometry

![Four-view drawing of the 10-cavity bar mould: 127.99 x 78.00 mm, 10.00 mm deep, 2 x 5 cavities with an embossed emblem]({ASSETS}bar-cad-4view.jpg)

Ten cavities in a **2 x 5** grid, outer envelope **127.99 x 78.00 mm**, overall
depth **10.00 mm**, circular emblem embossed into every cavity. This is the
drawing the mould is cut to (vector file: `assets/FGC-MOLD-001.dwg`).

The emboss is a **circular emblem** — outer ring plus interior form. It must be
fully formed on every square: no partial fill, no air pocket in the ring, no
flashing across the ring edge.

## 1B.2 The five cartons — final packed appearance

Each SKU has its own printed carton. **These are the approved appearances.** The
artwork on the line must match the image for the SKU being packed, and nothing
else.

:::gallery
![Body Guard carton — dark green with gold Art Nouveau line work]({ASSETS}box-body-guard.jpg)
Body Guard — dark green · chaga
![Brain Booster carton — black with gold line art of a mushroom and brain forms]({ASSETS}box-brain-booster.jpg)
Brain Booster — black · lion's mane
![Chill Shield carton — dark brown with purple and green geometric accents]({ASSETS}box-chill-shield.jpg)
Chill Shield — dark brown + purple/green · reishi
![Energy Spark carton — dark brown with teal and green stained-glass accents]({ASSETS}box-energy-spark.jpg)
Energy Spark — dark brown + teal/green · cordyceps flower
![Lady Glow carton — dark brown with green and teal bamboo fungus illustration]({ASSETS}box-lady-glow.jpg)
Lady Glow — dark brown + green/teal · bamboo fungus
:::

**What to check against these images:** the brand lockup at the top, the SKU name,
`85% DARK CHOCOLATE`, the spine text naming the fungus and the benefit, the gold
rule border, and the colour way. A carton matching none of these is not ours.

## 1B.3 The inner tray — how the bar is presented

![Dieline for the two-piece drawer box: left blank is the outer sleeve, right blank is the self-locking inner tray]({ASSETS}drawer-box.png)

The pack is a **drawer construction**: an outer printed sleeve plus an inner
open-top tray that slides out and holds the bar. The right-hand blank is the
tray — one piece, four walls, rounded corner locking ears, no adhesive. The
left-hand blank is the sleeve.

Consequences for the factory:

| Item | Requirement |
|---|---|
| Tray assembly | Fold and lock the tray square. A twisted or rhomboid tray will not slide in the sleeve — reject it at assembly, do not force it |
| Slide fit | The tray must slide freely without falling out when the sleeve is held vertically. If it falls out, the fit is loose and the pack is not acceptable |
| Bar seating | The bar sits flat in the tray with the emboss facing the sleeve opening. It must not rattle or shift when the closed pack is shaken |
| Sleeve | Square folds, no crushed corners, artwork aligned to the die line |

## 1B.4 Reference images still to be supplied

Two references are outstanding and will be added here when received. **Do not
begin production without them if they affect your process** — for the foil step
in particular, the wrap configuration determines whether your line can meet §10.1.

:::slot TO BE SUPPLIED
Finished bar, top face — showing gloss, emboss definition and snap lines
:::

:::slot TO BE SUPPLIED
Aluminium foil wrapping guide — fold sequence, end twist or fold-over, finished wrap appearance
:::

# 2A. COMPOSITIONAL STANDARD, ALLERGENS AND NUTRITION

This section is the basis of the label. **Nothing here may be estimated — every
figure is either calculated from a locked formula or measured by an accredited
laboratory, and the method is named.**

## 2A.1 Compositional standard

| Parameter | Specification | Tolerance | Method |
|---|---|---|---|
| Cacao solids (finished) | **85.0–85.6%** | ±0.3 | Calculation from couverture COA + lab verification |
| Total cocoa (incl. butter) | `[ FILL: calc from couverture ]` | — | Calculation |
| Cocoa butter | `[ FILL ]`% | — | Calculation |
| Milk solids | **0%** — non-dairy product | — | Formulation |
| Moisture | `[ FILL: 0.8–1.5 ]`% | — | Karl Fischer or oven |
| **Water activity (aw)** | **≤ 0.60** | — | Aw meter — chocolate is a low-aw product; any batch above 0.60 is a moisture/condensation failure |
| Total fat | `[ FILL ]` g/100 g | — | Lab (Soxhlet / Weibull) |
| Extract (any of the five) | **2.0 g/100 g** | ±0.1 g | Weigh-back against batch record |
| β-glucan | **reported, with method named** | — | Megazyme enzymatic |

## 2A.2 Allergen declaration and control

| Allergen (14 EU majors) | Status | Basis |
|---|---|---|
| **Soy** | **CONTAINS** — soy lecithin (E322) at 0.3% | Formulation |
| Milk | `[ FILL: contains / may contain / absent ]` | Couverture declaration — *most dark couverture is "may contain milk"* |
| Tree nuts | `[ FILL ]` | Couverture declaration + factory allergen matrix |
| Peanuts, gluten, egg, fish, crustaceans, molluscs, sesame, celery, mustard, lupin, sulphites | `[ FILL: absent / may contain ]` | Factory allergen matrix |

**Cross-contact control the factory must demonstrate:**

1. A written allergen matrix for the whole site, listing every product run on
   shared equipment.
2. Allergen changeover cleaning validated for the line (wet or dry clean, with a
   verification step recorded).
3. Segregated storage for the soy lecithin and any nut-containing material.
4. **"May contain" may only appear on the pack if the factory's matrix supports
   it.** Do not print a precautionary statement to cover an uncontrolled line —
   that is a labelling failure, not a defence.

## 2A.3 Nutrition declaration

`[ FILL: complete from an accredited laboratory analysis of the finished bar, or
from a validated nutrition-calculation software using the locked formula and the
supplier COAs. Do not populate from an online ingredient database. ]`

| Nutrient | Per 100 g | Per 10 g square | Method / source |
|---|---|---|---|
| Energy (kJ / kcal) | `[ FILL ]` | `[ FILL ]` | Calculation (Atwater) or lab |
| Total fat | `[ FILL ]` g | `[ FILL ]` g | Lab |
| — of which saturates | `[ FILL ]` g | `[ FILL ]` g | Lab |
| Carbohydrate | `[ FILL ]` g | `[ FILL ]` g | Lab |
| — of which sugars | `[ FILL ]` g | `[ FILL ]` g | Lab |
| Protein | `[ FILL ]` g | `[ FILL ]` g | Lab |
| Salt | `[ FILL ]` g | `[ FILL ]` g | Lab |

> **US labelling:** nutrition facts panel, serving size, and the "added sugars"
> line are required under 21 CFR 101.9. Serving size must reflect what people
> actually eat — for a 100 g bar sold as 10 squares, declare the realistic
> serving and keep it consistent with the pack copy.
>
> **EU labelling:** nutrition per 100 g is mandatory under 1169/2011 Art. 30;
> the 14-allergen declaration must be emphasised in the ingredient list.

---

# 3. RAW MATERIAL SPECIFICATIONS

## 3.1 RM-01 — Dark couverture
| Parameter | Requirement | AC |
|---|---|---|
| Cocoa solids | **87% ±0.5** — verified on arrival against the COA | COA on arrival |
| Fat | cocoa butter only; **no CBS / 代可可脂, no palm kernel oil, no compound coating** | declaration + COA |
| Format | callets or block `[ FILL ]` | visual |
| Appearance | glossy, no bloom, no foreign odour | visual + sensory |
| Heavy metals | Cd/Pb reported, within `[ FILL: limits ]` | COA |
| Lot traceability | lot code on every bag/box | record |
| Shelf life on arrival | ≥ `[ FILL: ___ ]` months remaining | label |

## 3.2 RM-02a–e — the five mushroom extracts (supplied by the Buyer)

**These five ingredients are supplied by Fungi Socolatae LLC. The factory does
not purchase them, does not approve them, and is not responsible for their
composition, identity, potency or testing.** Each SKU receives exactly one
extract, matched to its carton:

| Code | SKU | Extract |
|---|---|---|
| RM-02a | Body Guard | chaga |
| RM-02b | Brain Booster | lion's mane |
| RM-02c | Chill Shield | reishi |
| RM-02d | Energy Spark | cordyceps flower (蟲草花) |
| RM-02e | Lady Glow | bamboo fungus | Quality assurance of the extract is the Buyer's
obligation, discharged before the material ships.

What the factory must do is narrow and mechanical:

| Factory obligation | Detail |
|---|---|
| Receive and weigh | Weigh each drum on arrival; record weight against the dispatch note |
| Record identity | Write the drum's lot number and the date received into the batch record |
| Store correctly | Sealed, below 24 °C, RH below 60%, away from light and odour, segregated from other materials |
| Use as instructed | Add 2.0 g per 100 g bar per §6. Substitute nothing, blend nothing |
| Control the draw | Two-person weigh. Record any over-draw. Return the remainder in its original drum |
| Escalate damage only | If a seal is broken, the drum is damaged, or the lot number does not match the dispatch note, **stop, quarantine and notify the Buyer**. Do not attempt to assess the material yourself |

The extract's specification (species, fruiting body only, 8:1 dual extraction,
particle size, β-glucan, heavy metals, microbiology) is held in FG-SPEC-002 and
is warranted by the Buyer to the factory. **The factory is entitled to rely on
the drum as delivered.** It is not expected to re-test, re-identify or audit the
material, and no clause of this specification makes it liable for the extract's
composition.

> **Limit of responsibility:** the factory answers for what it does with the
> extract — weighing, storage, dispersion, and the finished bar's uniformity.
> It does not answer for what the extract is.

## 3.3 RM-03 / RM-04 / RM-05
Cocoa butter: 100% pure, deodorised, food grade, COA.
Lecithin: non-GMO soy or sunflower `[ FILL ]`, food grade, COA.
Vanilla: `[ FILL: type and form ]`, COA.

---

# 4. RECEIVING & INCOMING INSPECTION

Record on the **Goods Receipt Form** (Appendix A). Nothing enters production
without a released GRN.

| Step | Action | Record |
|---|---|---|
| 4.1 | Check seal integrity and vehicle condition on arrival | GRN |
| 4.2 | Verify COA against §3 for every lot | GRN + COA filed |
| 4.3 | Weigh delivered quantity; record actual vs invoice | GRN |
| 4.4 | Sample per `[ FILL: sampling plan ]` and retain | sample log |
| 4.5 | Quarantine until released by `[ FILL: role ]` | quarantine tag |
| 4.6 | Assign internal lot number; link to supplier lot | lot register |
| 4.7 | Reject and segregate any lot failing an AC; notify Buyer within 24 h | NCR (§14) |

**Temperature on arrival:** couverture ≤ `[ FILL: ___ °C ]`; extract per its own
storage spec `[ FILL ]`. Record actual readings, not "OK".

---

# 5. STORAGE

| Material | Temp | RH | Light | Max hold before use |
|---|---|---|---|---|
| Couverture | `[ FILL: 16–18 °C ]` | ≤50% | dark | `[ FILL ]` months |
| Extract | `[ FILL ]` | `[ FILL ]` | dark, sealed | `[ FILL ]` months |
| Finished bars | ≤24 °C | ≤60% | dark | shelf life |
| Packaging | ambient, dry | ≤60% | — | `[ FILL ]` |

FIFO enforced. Any material held outside these conditions is quarantined and
assessed by the Buyer before use.

---

# 6. FORMULATION & BATCH MAKE-UP

**Batch size:** `[ FILL: ___ kg ]` finished chocolate (= `[ FILL ]` bars).
Define the minimum batch the factory can run economically — smaller batches
mean more frequent tempering and more variability.

| Step | Operation | Parameter | Record |
|---|---|---|---|
| 6.1 | Verify all lots released and within shelf-holding limits | — | batch record |
| 6.2 | Weigh each component **separately** on a calibrated scale | tolerance ±0.5% per component | weight slip, signed |
| 6.3 | Record scale calibration date | within `[ FILL: ___ ]` months | record |
| 6.4 | Pre-blend extract with a small portion of melted couverture to wet out particles | `[ FILL: ratio and temp ]` | batch record |
| 6.5 | Add pre-blend to main mass | — | batch record |

> **Two-person check on the extract weight.** It is the highest-value ingredient
> and the only one whose under-dosing silently destroys the brand promise.

---

# 7. PROCESS FLOW & PARAMETERS (🔒 core, `[ FILL ]` machine-specific)

| # | Stage | Parameter | AC | Record |
|---|---|---|---|---|
| 7.1 | Melt couverture | **45–50 °C** | fully melted, no unmelted callets | temp log |
| 7.2 | Add extract pre-blend + cocoa butter + lecithin | hold 45–50 °C | uniform, no lumps | visual |
| 7.3 | Conche / refine | `[ FILL: ___ min at ___ °C ]` | particle size <30 µm; no grittiness | gauge / sensory |
| 7.4 | Cool | to **~27 °C** | — | temp log |
| 7.5 | Seed | unmelted callets `[ FILL: % ]` | seed fully dispersed | visual |
| 7.6 | Reheat (temper) | **31–32 °C** dark | temper index `[ FILL: ___ ]` | temper meter |
| 7.7 | Hold at temper | 31–32 °C, agitation `[ FILL ]` | no drift >1 °C | temp log |
| 7.8 | Deposit into moulds | weight `[ FILL: ___ g ± ___ g ]` per cavity | 10 cavities × 10 g | check-weigher |
| 7.9 | Vibrate / tap to degas | `[ FILL: ___ s at ___ Hz ]` | no visible air bubbles on face | visual |
| 7.10 | Cool / set | **12–18 °C** `[ FILL: tunnel time ]` | released cleanly from mould | visual |
| 7.11 | Demould | — | no cracking, no sticking, emboss fully formed | visual |
| 7.12 | Cure / stabilise | `[ FILL: ___ h at ___ °C ]` | — | record |
| 7.13 | Wrap / foil | foil seal intact, no tearing | seal integrity | visual |

**Tempering is the make-or-break step.** A bar that is out of temper blooms in
transit and looks defective even though it is safe to eat. The factory's
quotation calls bloom "normal" — this specification does not. See §9.3.

---

# 8. IN-PROCESS CONTROLS (IPC)

| # | Control point | Frequency | Method | Limit | Action if out |
|---|---|---|---|---|---|
| 8.1 | Component weights | every batch | calibrated scale | ±0.5% | stop, re-weigh, NCR |
| 8.2 | Melt temperature | continuous | probe, logged | 45–50 °C | adjust |
| 8.3 | Temper temperature | continuous | probe | 31–32 °C | re-temper |
| 8.4 | Temper quality | every `[ FILL: ___ ]` min | temper meter / gloss test | `[ FILL ]` | re-temper batch |
| 8.5 | Particle size | every batch | `[ FILL: gauge ]` | <30 µm | re-conche |
| 8.6 | Deposit weight | every `[ FILL: ___ ]` bars | check-weigher | 10 g ± `[ FILL ]` | adjust depositor |
| 8.7 | Bar geometry / emboss | hourly | visual vs golden sample | matches | stop, adjust mould/temper |
| 8.8 | Metal detection | 100% of bars | metal detector `[ FILL: Fe/non-Fe ]` | none detected | reject, investigate |
| 8.9 | Seal integrity | every `[ FILL ]` | visual + `[ FILL: vacuum/pull test ]` | intact | rewrap |
| 8.10 | Lot coding | every unit | printed/inkjet | legible, correct | stop line |

**Every IPC deviation is recorded on the batch record** — including ones that
were corrected. A clean batch record with no deviations at all is suspicious on
a first run; accuracy matters more than tidiness.

---

# 9. FINISHED PRODUCT — QC & RELEASE

## 9.1 Physical
| Test | Method | AC |
|---|---|---|

| Dimensions (bar) | callipers | **128 × 78 × 10 mm** ± `[ FILL ]` (confirmed, FGC-DIM-001) |
| Weight | calibrated scale, `[ FILL: n ]` bars | **100 g ± `[ FILL: 2 ]` g — confirmed attainable** |
| Squares per bar | count | exactly **10** in a **2 × 5** grid; emboss = circular emblem (outer ring + spiral) fully formed |
| Weight per cavity | each of the 10 cavities, first batch | **10.0 g ± `[ FILL ]` g per cavity** — PC moulds flex, so check all ten, not a pooled sample |
| Emboss | visual vs golden sample | FC monogram fully formed on every square |
| Colour / gloss | visual vs golden sample under `[ FILL: lux ]` | match |
| Snap | sensory panel `[ FILL: n ]` people | clean snap, no crumb |
| Bloom | visual, 100% of sample | **≤ `[ FILL: ___ % ]` of units** — no visible fat or sugar bloom |
| Foreign matter | 100% metal detection + visual | none |

## 9.2 Chemical / microbiological (per batch, third-party)
| Test | Limit | Lab |
|---|---|---|
| Cd, Pb (finished bar) | `[ FILL: limits — confirm against the destination market ]` | `[ FILL: accredited lab ]` — **ICP-MS** |
| As, Hg | `[ FILL: limits ]` | same — **ICP-MS** |
| β-glucan | reported **with named method** | same |
| TPC / yeast & mould | `[ FILL ]` CFU/g | same — ISO 4833 / ISO 21527 |
| E. coli / Salmonella | absent | same — ISO 16649 / ISO 6579 |
| Pesticides | pass | same — multi-residue GC-MS/MS + LC-MS/MS |

> 🔒 **Nothing prints on pack or site until this COA exists.** Until then the
> specification, the artwork and the website all say "awaiting report".

## 9.3 The bloom standard
The quotation states bloom is "normal". This specification replaces that with a
measurable standard:

- Bloom rate on arrival at destination: **≤ `[ FILL: ___ % ]` of units**.
- Cause classification: temper-related (factory) vs transit-related (logistics) —
  determined from the retained sample held at the factory.
- Remedy: rework → credit → replacement, per the Quality Agreement.

Without a retained sample at the factory, cause cannot be proven and the
factory will always blame transit. **Retained samples are the evidence.**

## 9.4 Release
Batch released only when: all IPC records complete · all §9.1 tests pass · §9.2
COA received and reviewed · retained samples sealed · lot code assigned ·
Buyer written approval issued. Release is a **Buyer** decision, not the factory's.

---

# 10. PACKAGING SPECIFICATION

## 10.1 Primary (touches the product)
| Element | Spec |
|---|---|
| Inner wrap | **thin aluminium foil sheet**, food-grade, `[ FILL: thickness in µm ]`, `[ FILL: plain or gold ]`; hand/semi-auto wrap, **no heat seal**; barrier and tamper evidence are carried by the carton |
| Fold / seal | fold ends over; `[ FILL: sticker tab / crimp / none ]` — confirm with packer |
| Print on foil | `[ FILL: none / lot code stamped ]` — if none, lot code must be on carton and inner sleeve |

## 10.2 Secondary (the carton)
| Element | Spec |
|---|---|
| Carton | **135 × 86 × 13 mm external**; rigid board `[ FILL: gsm ]`, matte Cacao Obsidian, soft-touch laminate; **verify internal height clears a 10.2 mm wrapped bar** (FGC-DIM-001 §2.2) |
| Brand panel | **sticker or sleeve, not printed into the film** (rebrand cost bounded) |
| Artwork | `[ FILL: FG-ART-001 rev ___ ]` — only Buyer-approved artwork may be printed |
| QR | on-pack, resolves to that batch's COA |
| Print colours | PMS per brand guide; foil Kurz Luxor 385 `[ FILL: confirm with printer ]` |
| Dieline tolerance | `[ FILL: ± ___ mm ]` |

### 10.2.1 Wrong-carton control — the highest-risk defect in this run

Five SKUs share one bar but have five different cartons. **A correct bar in the
wrong carton is a labelling failure, a false ingredient declaration and a false
claims statement at the same time**, and it is visible to any customer who reads
the box. This is the single most likely way this run fails.

| Control | Requirement |
|---|---|
| One SKU at a time | Only the current SKU's cartons at the packing station. All other cartons sealed and palletised elsewhere |
| Line clearance | Before starting a SKU, remove and count out every carton of the previous SKU. Record the clearance |
| Count reconciliation | At the end of each SKU: bars made, bars packed, cartons consumed. Cartons consumed must equal bars packed; a discrepancy is an NCR |
| 100% artwork check | The first 5 and the last 5 cartons of each SKU are checked against the approved artwork for **that** SKU, and signed off |
| In-process spot check | Every 50 cartons: confirm the carton's SKU matches the extract drum in use |
| Quarantine on doubt | Any carton whose SKU cannot be confirmed is quarantined, not shipped |

## 10.3 Tertiary (shipping)
| Element | Spec |
|---|---|
| Shipper | `[ FILL: corrugated grade ]`, `[ FILL: bars per shipper ]` |
| Inner protection | `[ FILL ]` |
| Thermal | insulated liner + gel pack where ambient >24 °C `[ FILL: trigger temp ]` |
| Seal | tamper-evident seal across flap |
| Label | product, lot, quantity, handling marks per §12 |

## 10.4 Packaging arrival conditions
| Check | AC |
|---|---|
| Artwork matches approved revision | exact match |
| Colour vs approved proof | `[ FILL: ΔE ≤ ___ ]` or visual match |
| Foil adhesion | no flaking |
| Sticker adhesion | no lifting at 24 h |
| Quantity | exact count, no short-ship |

---

# 11. LABELLING & CODING

## 11.1 Mandatory content
Legal name and address of the responsible entity (**Fungi Socolatae LLC**),
product name, net weight (100 g), ingredient list in descending order,
allergen declaration (soy), storage instruction, best-before, batch/lot code,
country of origin, and the compliance statement
`Zero psilocybin · Zero amanita muscaria · Zero added caffeine`
`[ FILL: confirm final wording with regulatory review ]`.

### 11.1.1 Per-SKU ingredient declaration

**The ingredient declaration differs by SKU and must name that SKU's own fungus.**
The carton is printed, so the declaration is already fixed on it — the factory's
duty is to **verify the carton in hand matches the extract in the drum**, not to
print anything.

| SKU | Declared fungus (in the ingredient list) |
|---|---|
| Body Guard | chaga (*Inonotus obliquus*) |
| Brain Booster | lion's mane (*Hericium erinaceus*) |
| Chill Shield | reishi (*Ganoderma lucidum*) |
| Energy Spark | cordyceps flower (*Cordyceps militaris*) |
| Lady Glow | bamboo fungus (*Dictyophora indusiata*) |

**Check before packing:** the fungus named on the carton must match the drum's
SKU label. A mismatch is a stop-and-quarantine event, not something to note and
continue. Eight of the ten possible mismatches produce a declaration that is
simply false.

### 11.1.2 Claims boundary

Pack copy on some SKUs uses benefit language (e.g. "cognitive clarity",
"cortisol regulation", "systemic defense"). **The factory makes no claim and is
not responsible for claim substantiation** — that is the Buyer's regulatory
obligation. The factory's obligation is to print and pack only the approved
artwork, unaltered. If an employee believes a claim on the carton is unlawful,
the correct action is to notify the Buyer in writing and continue to the extent
safe, not to alter or over-sticker the carton.

## 11.2 Prohibited content
🔒 No structure/function claims. No "supports memory", "boosts focus",
"cortisol regulation", "systemic defence", "cognitive clarity", "clinically
proven", "detox", "immune boosting". No medical imagery. No ™ or ® until
trademark clearance returns.

## 11.3 Lot coding scheme
Format: `FG-FOC-YYWW-NNN`
- `FG` brand · `FOC` SKU · `YYWW` year + week of production · `NNN` batch sequence
- Example: `FG-FOC-2648-001`
- **`[ FILL: confirm scheme with factory's inkjet capability ]`**

## 11.4 Date coding
Best-before format `[ FILL: DD/MM/YYYY or MM/YYYY ]`, applied to secondary and
tertiary where the primary cannot carry it. Position: `[ FILL ]`.

## 11.5 QR behaviour
One QR per carton resolving to `funguychocolate.com/lab-results?lot=<code>`.
Test every batch: scan must land on the correct lot record. A QR that 404s is
worse than no QR.

---

# 12. CARTONING, PALLETISATION & WAREHOUSE HANDLING

| Item | Spec |
|---|---|
| Bars per inner | **1** (bar in foil, in its own carton) |
| Inners per shipper | `[ FILL: ___ — confirm with forwarder ]` |
| Shippers per layer | `[ FILL ]` |
| Layers per pallet | `[ FILL ]` |
| Pallet type | `[ FILL: Euro 1200×800 / 1200×1000 ]` |
| Pallet height (incl. pallet) | ≤ `[ FILL: ___ mm ]` |
| Pallet weight | ≤ `[ FILL: ___ kg ]` |
| Stretch wrap | `[ FILL: gauge, turns ]` |
| Corner boards | `[ FILL: yes/no ]` |
| Pallet label | 2 sides: product, lot, qty, net/gross weight, dates, handling |
| Handling marks | `KEEP COOL — BELOW 24°C` · `DO NOT STACK MORE THAN __ HIGH` · `FRAGILE — CHOCOLATE` |
| Warehouse temp | ≤24 °C, ≤60% RH, no odour |
| Stacking | no double-stacking shippers above `[ FILL ]` |

---

# 13. SAMPLING & RETENTION

| Sample type | Quantity | Held by | Duration |
|---|---|---|---|
| Golden sample | `[ FILL: 3 ]` bars | both parties | life of product |
| Batch retention | `[ FILL: 6 ]` bars per lot | factory, sealed, at 20 °C | `[ FILL: shelf life + 6 months ]` |
| Pre-shipment | `[ FILL ]` bars per lot | Buyer | until delivery accepted |
| Arrival sample | `[ FILL ]` bars | Buyer | 30 days |
| Transit-abuse sample | `[ FILL ]` per shipment | Buyer | 30 days |

Retained samples are sealed, labelled with lot and date, and **photographed on
sealing**. They are the only way to prove whether bloom was born at the factory
or in transit.

---

# 14. NON-CONFORMANCE & DEVIATION

**NCR required for:** any IPC out of limit, any §9 failure, wrong artwork, wrong
lot code, short/over weight, damaged packaging, foreign matter, temperature
excursion.

| Step | Action | Timing |
|---|---|---|
| 14.1 | Stop and segregate affected material | immediately |
| 14.2 | Raise NCR: what, how many, when, suspected cause | within 24 h |
| 14.3 | Notify Buyer in writing | within 24 h |
| 14.4 | Buyer decides: accept with concession / rework / reject | `[ FILL: ___ ]` days |
| 14.5 | Corrective action agreed; root cause recorded | before next batch |
| 14.6 | Repeat NCR on same cause → escalation under Quality Agreement §7 | — |

**Nothing is shipped "to be sorted later".** Concession must be in writing.

## 14.7 Acceptance, rejection and the referee lab

A specification only has force if a failed result has a consequence. These are
the consequences.

| Item | Term |
|---|---|
| **Sampling plan** | Attribute sampling to **AQL `[ FILL: 1.0 / 2.5 ]`** on the decisive defects in §9.1; first batch may be 100% inspected at the Buyer's option |
| **Decisive tests** | Net weight, dimensions, bloom/appearance against the golden sample, seal integrity, lot coding, cacao solids, allergens on pack |
| **Right to reject** | The Buyer may reject all or part of a consignment where any decisive test fails. Rejection is not subject to the factory's agreement once a referee result confirms it |
| **Referee laboratory** | `[ FILL: accredited lab name ]`. Where the factory's result and the Buyer's result disagree, the referee lab's result is final and binding on both |
| **Who pays** | The party whose result is wrong bears the referee cost. If the referee confirms the Buyer, the factory also bears freight both ways |
| **Remedy ladder** | 1. Rework at factory cost → 2. Credit note for the affected quantity → 3. Replacement at factory cost → 4. Termination under the Quality Agreement after two consecutive failed batches |
| **Retention** | Retained samples from both parties must be available for the referee test. Samples that were not retained cannot be used in a dispute |
| **Payment** | The final balance is not payable on a consignment that has failed a decisive test and has not been reworked, credited or replaced |

> **Why this clause exists:** a specification with no rejection right is a
> request. A specification with a rejection right, a referee lab and a remedy
> ladder is a contract term.

---

---

# 15. TRACEABILITY & RECORDS

Every bar must trace to: production date → batch record → extract drum lot →
couverture lot → packaging lot → QC results → the COA.

| Record | Retained by | Years |
|---|---|---|
| Batch record (weights, temps, IPC, signatures) | factory | 5 |
| COAs (raw and finished) | both | 5 |
| Goods receipt forms | factory | 5 |
| NCRs and corrective actions | both | 5 |
| Distribution records (who got which lot) | Buyer | 5 |
| Retained sample log | factory | 5 |

Records available to the Buyer on request, and on audit, announced or not.

---

# 16. LOGISTICS AFTER THE BATCH IS DONE

## 16.1 Release to ship
Do not book freight until: batch released (§9.4) · pre-shipment inspection
passed · balance payment terms satisfied · export documents complete.

## 16.2 Pre-shipment inspection
| Check | Detail |
|---|---|
| Quantity | count shippers against PO |
| Identity | lot codes match the batch record |
| Packaging | carton condition, seal integrity, artwork revision |
| Sampling | open `[ FILL ]` shippers, inspect bars |
| Photographs | pallet, labels, opened shipper, bars — dated, sent to Buyer |
| Result | written pass/fail before the forwarder collects |

## 16.3 Incoterm & responsibility
`[ FILL: EXW / FOB [port] / CIF ___ / DAP ___ / DDP ___ ]`

| Incoterm | Who books freight | Who pays duty | Who owns goods in transit |
|---|---|---|---|
| EXW | Buyer | Buyer | Buyer from factory door |
| FOB | Buyer | Buyer | Buyer from ship's rail |
| CIF | Seller | Buyer | Buyer from loading |
| DAP | Seller | **Buyer** | Buyer at destination |
| DDP | Seller | **Seller** | Buyer at delivery |

> **Decision `[ FILL ]`.** DDP looks simplest for the customer but shifts duty
> and import risk onto the factory — which a small OEM may not be able to carry.
> DAP with us as importer of record is usually the honest split. Confirm with
> the customs broker before agreeing.

## 16.4 Mode & routing
| Field | Value |
|---|---|
| Mode | `[ FILL: air / sea / sea-air LCL ]` |
| Origin airport/port | `[ FILL: TPE / KHH / TXG ]` |
| Destination | `[ FILL ]` |
| Transit time commitment | `[ FILL: ___ days ]` |
| Cut-off day/time | `[ FILL ]` — avoid weekend sits |
| Seasonal rule | **no sea freight May–Sep**; air or sea-air only, or defer |

## 16.5 Cold chain / melt control
| Item | Spec |
|---|---|
| Ambient trigger for insulation | >24 °C `[ FILL: confirm ]` |
| Insulation | `[ FILL: liner type, gel pack count ]` |
| Thermal indicator | `[ FILL: type, calibrated ]` — only if genuinely validated |
| Max transit | `[ FILL: ___ days ]` |
| Receiving instruction | photograph indicator on arrival |
| Melt guarantee | `[ FILL: offer / not offer ]` — offer only when the data supports it |

## 16.6 Export documents (factory prepares, Buyer verifies)
1. Commercial invoice (buyer = Fungi Socolatae LLC, EIN shown)
2. Packing list (shipper count, weights, dimensions)
3. Certificate of Origin — `[ FILL: country of manufacture ]`
4. Air waybill / bill of lading
5. Factory's FDA food facility registration number + US agent
6. **Finished-bar COA — five, one per SKU** (the extracts' COAs are supplied by the Buyer and travel with the shipment)
7. Product specification sheet (this document, current revision)
8. Insurance certificate `[ FILL: who arranges ]`

## 16.7 Import (Buyer arranges)
1. **FDA Prior Notice** filed before arrival — no filing, no entry
2. **FSVP** importer records for the foreign supplier
3. Entry declaration + HS code 1806 classification
4. Duty + VAT/GST paid; record actual landed cost per bar
5. Broker's arrival notice and delivery booking

## 16.8 Receiving at destination
| Step | Action |
|---|---|
| 16.8.1 | Inspect pallet/carton condition before signing |
| 16.8.2 | Check thermal indicator; photograph |
| 16.8.3 | Open `[ FILL ]` shippers; check bloom, breakage, seals |
| 16.8.4 | Verify lot codes against shipping documents |
| 16.8.5 | Record temperature on arrival |
| 16.8.6 | Quarantine until the arrival inspection passes |
| 16.8.7 | On pass: enter batch into Shopify `fgc_batch`, publish COA, go live |
| 16.8.8 | On fail: NCR to factory within `[ FILL: ___ ]` days with photographs |

> **The clock starts at delivery, not at complaint.** Arrival inspection within
> `[ FILL: 48 ]` hours is a condition of the melt guarantee.

## 16.9 Landed cost per bar — fill after the first shipment
| Line | Amount |
|---|---|
| Factory price per bar (ex-tax) | `[ FILL ]` |
| Local business tax / VAT at origin | `[ FILL: rate and basis in the factory's jurisdiction ]` |
| Extract (if buyer-supplied) | `[ FILL ]` |
| Packaging | `[ FILL ]` |
| Freight + insurance | `[ FILL ]` |
| Duty | `[ FILL ]` |
| Destination VAT/GST (recoverable?) | `[ FILL ]` |
| Broker / importer fees | `[ FILL ]` |
| COA per batch amortised | `[ FILL ]` |
| **Total landed cost per bar** | `[ FILL ]` |

This table is the only number that matters for pricing. internal reference assumes
~an earlier cost assumption; replace the assumption with this figure after shipment one.

---

# 17. CHANGE CONTROL

Any change to material, supplier, process, facility, mould or artwork requires
**60 days' written notice** and Buyer written approval before implementation.

| Change type | Approval | Retest |
|---|---|---|
| Extract species, supplier or ratio | Buyer notifies in writing, new extract COA issued by Buyer | full batch |
| Couverture origin or % | Buyer | sample batch |
| Process parameter | Buyer | IPC validation |
| Facility or line | Buyer | full audit |
| Artwork | Buyer, written | proof sign-off |

**Unapproved change = grounds for rejection of the entire batch at the
factory's cost.**

---

# 18. SIGN-OFF

By signing, the factory confirms it can meet **every** line in this
specification, and that any line it cannot meet has been stated in writing.

| | Buyer — Fungi Socolatae LLC | Factory — [SUPPLIER LEGAL NAME] |
|---|---|---|
| Name | | [OEM SIGNATORY] |
| Title | | |
| Signature / chop | | |
| Date | | |
| Revision confirmed | FGC-MPS-001 rev ____ | — |

---

# APPENDIX A — GOODS RECEIPT FORM (template)
Date · supplier · PO no. · material · supplier lot · quantity ordered/received ·
COA present Y/N · temp on arrival · packaging condition · released by · notes.

# APPENDIX B — BATCH RECORD SHEET (template)
Batch no. · date · shift · operator · all component weights actually weighed ·
melt/temper temps logged · IPC results at each checkpoint · deviation notes ·
quantity good/rejected · retained samples taken · QC sign-off · released by.

# APPENDIX C — PRE-SHIPMENT INSPECTION CHECKLIST
Quantity · lot identity · carton condition · seal integrity · artwork revision ·
samples opened · bloom visual · photographs taken · pass/fail · inspector · date.

# APPENDIX D — FIELDS THE FACTORY MUST COMPLETE

The factory fills these in before signing §18 and returns the completed sheet:

| Category | Items to complete |
|---|---|
| Equipment | tempering machine model · refiner · depositing method · cooling tunnel temperature · metal detector model |
| Process | actual temper curve · deposit tolerance · cooling time · ageing time and conditions |
| Testing | particle-size instrument · sampling plan (AQL) · accredited laboratory name · confirmed heavy-metal limits |
| Coding | lot-number format · best-before format |
| Moulds | number of PC mould sets · rated cycle life · cleaning method |
| Verification | who performs and who verifies each critical control |
| Sign-off | §18 date, name and signature |

**No field may remain blank at sign-off.** A blank field means the factory has
not confirmed it can meet that clause.

# APPENDIX E — PROCESS MAP AND INPUT/OUTPUT REGISTER

This appendix is the process view of the same requirements: what enters each
step, what leaves, who receives it, and which record proves it happened. Use it
when training a new line, and when investigating where a defect entered.

## E.1 The process network

Each box is a controlled process. Arrows are hand-offs; the text on the arrow is
what must be true at that hand-off for the next process to start.

**This map runs five times — once per SKU, 500 bars each.** Complete one SKU
through P9 before starting the next; do not interleave SKUs.

```
   [ P1  RECEIVING ]  --couverture COA verified, extract weighed and lot recorded-->
          |
          v
   [ P2  STORAGE ]   --material in date, seal intact, temp logged-->
          |
          v
   [ P3  FORMULATION ]  --weighed batch record signed by 2 people-->
          |
          v
   [ P4  REFINE / CONCHE ]  --particle size <30 um verified-->
          |
          v
   [ P5  TEMPER + DEPOSIT ]  --temper curve recorded, weight 100 +/-2 g-->
          |
          v
   [ P6  COOL + DEMOULD ]  --gloss and snap per golden sample-->
          |
          v
   [ P7  WRAP + CARTON ]  --foil intact, carton artwork matches approval-->
          |
          v
   [ P8  QC + RELEASE ]  --COA complete, Buyer written approval-->
          |
          v
   [ P9  SHIP ]  --pre-shipment checklist signed, docs complete-->
```

## E.2 Input/output register

Every process states what enters, from where, under what condition; and what
leaves, to whom, to what standard. A process missing either column is not
controlled.

| # | Process | Input (source, condition) | Output (receiver, standard) | Measure | Record |
|---|---|---|---|---|---|
| P1 | Receiving | Couverture (approved supplier, COA ≥87.0% cacao solids); extract (Buyer-supplied, sealed drum) | Accepted material (store, seals intact) or rejected (held, NCR) | Cocoa solids on COA; extract drum weight vs dispatch note | Goods receipt note (App A) |
| P2 | Storage | Accepted material (P1) | In-date material (formulation, within shelf life) | Temperature ≤24 °C, RH ≤60% | Temperature log |
| P3 | Formulation | Material (P2); locked formula §6; **the one extract for this SKU** | Weighed batch (refining, within tolerance) | Each component within ±0.5% of target; **drum SKU matches carton SKU** | Batch record (App B) |
| P4 | Refine/conche | Weighed batch (P3) | Refined mass (tempering, <30 µm) | Particle size by gauge | Batch record |
| P5 | Temper/deposit | Refined mass (P4); PC moulds (clean, dry) | Deposited bars (cooling, 100 ± 2 g) | Temper curve; weight per cavity | Temper log; weight sheet |
| P6 | Cool/demould | Deposited bars (P5) | Demoulded bars (wrapping, gloss + snap OK) | Visual vs golden sample | Batch record |
| P7 | Wrap/carton | Bars (P6); foil, **this SKU's cartons** (Buyer) | Packed units (QC, complete) | Seal intact; **carton SKU = extract SKU**; artwork match | Packing record |
| P8 | QC/release | Packed units (P7); lab results | Released lot (ship, with **its own COA**) | All §9 criteria met | COA (one per SKU); release note |
| P9 | Ship | Released lot (P8) | Consignment (Buyer, on time, in condition) | Pre-shipment checklist; temp in transit | Shipping docs §16.6 |

## E.3 Interfaces that most often fail

| Interface | Failure mode | Control |
|---|---|---|
| Buyer → factory (extract) | Drum arrives damaged, or weight short | §3.2 receipt discipline; stop and notify the Buyer |
| Receiving → storage | Material accepted on trust, COA unread | §4 requires COA review before acceptance |
| Formulation → refine | Over-draw of the expensive extract | §6 two-person weigh, over-draw logged |
| Temper → deposit | Moulds cold or wet, bars bloom | §7 pre-heat and dry check |
| QC → ship | Product shipped before release note signed | §16.1 release-to-ship gate |
| Factory → Buyer (docs) | Missing COA blocks import at destination | §16.6 document checklist |

---

# APPENDIX F — CLAUSE CROSS-REFERENCE

For audits. Left column is the requirement area; right column is where this
specification satisfies it.

| Requirement area | This document |
|---|---|
| Scope and exclusions | §0.1 |
| Roles, responsibility, authority | §0.2 |
| Product identification and version control | §1, header |
| Compositional standard | §2A.1 |
| Allergen declaration and control | §2A.2 |
| Nutrition declaration | §2A.3 |
| Raw material specifications | §3.1–§3.3 |
| Externally provided processes and materials | §3, §4 |
| Receiving and incoming inspection | §4 |
| Storage and preservation | §5 |
| Formulation and batch make-up | §6 |
| Production and process control | §7 |
| In-process control and monitoring | §8 |
| Finished product verification | §9.1–§9.3 |
| Release of product | §9.4, §16.1 |
| Packaging (product contact and otherwise) | §10.1–§10.4 |
| Labelling | §11.1–§11.5 |
| Handling, storage, distribution | §12, §16 |
| Sampling and retention | §13 |
| Nonconformity and corrective action | §14, §14.7 |
| Traceability and records | §15 |
| Logistics and delivery | §16 |
| Control of changes | §17 |
| Management sign-off and competence | §18 |
| Process map and interfaces | Appendix E |
| Records and forms | Appendices A–D |

## Sources
- Locked formulation and process: project source documents (not published).
- Quotation [QUOTATION REFERENCE], [SUPPLIER LEGAL NAME]
- internal reference (OEM clauses), internal reference (spec, price, COGS), internal reference (factory pack),
  the brand guide (packaging and labelling rules), internal reference (name).
