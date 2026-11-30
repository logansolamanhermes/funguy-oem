# MASTER MANUFACTURING SPECIFICATION
## FUN GUY CHOCOLATE — THE BAR
**Document:** FGC-MPS-001 · **Revision:** 0.1 DRAFT · **Date:** 16 November 2026
**Buyer:** Fungi Socolatae LLC (Wyoming, US) · **Brand:** Fun Guy Chocolate
**Manufacturer:** [SUPPLIER LEGAL NAME / 供應商名稱], Taichung
**Production context (16 Nov 2026):** **2,500 cartons on hand**; **bar 128 × 78 × 10 mm confirmed, 100 g confirmed by test pour**; **PC plastic moulds, not steel**; **87% couverture decided, label 85%**; wrap is thin aluminium foil sheet. **Five printed SKUs exist — see the SKU conflict in FGC-DIM-001 §3 and resolve before production.**

**Status:** FRAMEWORK — fields marked `[ FILL ]` must be completed and signed before production. Fields marked `🔒` are locked decisions and must not be changed without a written revision.

---

## HOW TO USE THIS DOCUMENT

This is the single controlling specification for the bar. If a downstream
document (purchase order, artwork, COA) contradicts it, **this document wins**
unless it has been formally revised.

- Every `[ FILL ]` is a decision only the Buyer can make.
- Every 🔒 is already decided. The factory implements; it does not improvise.
- Every table with `AC` (acceptance criteria) is a **release gate**. Product
  that fails an AC is not shipped; see §14.
- The factory signs §18 to confirm it can meet every line. **Any line it cannot
  meet must be stated in writing before the quotation is finalised**, not after
  the first batch fails.

**Revision control:** any change to a 🔒 field requires a new revision number,
Buyer signature, and written acknowledgement from the factory. Verbal
agreements are void.

---

# SECTION 0 — DECIDED: 85% ON 87% COUVERTURE

**Cacao percentage: settled. Label 85%, using 87% couverture.**

The buyer selected **option B**: 98 g of **87% couverture** plus 2 g extract.

| Check | Calculation | Result |
|---|---|---|
| Cocoa from couverture | 98 g × 0.87 | **85.26 g** |
| Total bar | 100 g | — |
| **Finished cacao** | 85.26 / 100 | **85.3% → label 85% ✓** |

`83%` is **no longer a live option** — the packaging artwork says 85% and the
formulation now supports it. The spec, artwork, COA and website all read 85%.

**What this cascades into (all must be updated together):**

| Item | Change |
|---|---|
| Couverture purchase spec | **87% cocoa solids ±0.5**, cocoa butter only, no CBS |
| RM-01 supplier part number | `[ FILL: 87% product code ]` — confirm availability and price |
| Finished-cacao acceptance | **85.0–85.6%** on the COA; anything below 85% cannot be labelled 85% |
| Artwork | no change — already says 85% |
| Website / brand guide | no change — already says 85% |
| Cost | 87% couverture costs more than 85%; `[ FILL: price delta per kg ]` |

> **Verification gate:** the first production batch's COA must show finished cacao
> ≥85.0%. If the couverture ships at 86.4% instead of 87%, the bar is 84.7% and
> the label becomes false. **Test the couverture on arrival, not the finished bar
> only** — a couverture shortfall must be caught before 2,000 bars are poured.

---

# 1. PRODUCT IDENTITY

| Field | Requirement |
|---|---|
| Product name (internal) | FGC-BAR-100-FOCUS |
| Commercial name | FOCUS — LION'S MANE |
| Description | Moulded dark chocolate bar with lion's mane extract inclusion |
| Format | **100 g net — CONFIRMED by test pour** · 10 snap-apart squares (~10 g each) · **bar 128 × 78 × 10 mm — CONFIRMED** · carton 135 × 86 × 13 mm (FGC-DIM-001) |
| Target consumer | Adult, 18+ · no medical claims |
| Shelf life | `[ FILL: ___ months ]` at ≤24 °C / ≤60% RH |
| Storage | Cool, dry, odour-free, away from light; **never above 24 °C** |
| Carton | 135 × 86 × 13 mm external, board thickness **[ FILL: confirm — see FGC-DIM-001 §2.2 ]** |
| Wrap | **thin aluminium foil sheet**, hand or semi-auto, no seal (see FGC-DIM-001 §2.3) |
| Country of manufacture | Taiwan |
| HS code | `[ FILL: 1806.xx.xx ]` — confirm with customs broker |
| Mode of sale | DTC e-commerce + wholesale, one unit per carton |

---

# 2. BILL OF MATERIALS — PER 100 g BAR (🔒)

| # | Component | Mass/bar | % | Specification ref | Supplier |
|---|---|---|---|---|---|
| 1 | Dark couverture **87% cocoa solids**, cocoa butter only | 98.0 g | 98.0% | RM-01 | `[ FILL: Cacao Barry / Callebaut / Valrhona + product code ]` |
| 2 | Lion's mane 8:1 dual extract, 100% fruiting body, milled <30 µm | 2.0 g | 2.0% | RM-02 | `[ FILL: supplier name ]` |
| 3 | Cocoa butter (added for viscosity) | 1.5 g | 1.5% | RM-03 | `[ FILL ]` |
| 4 | Soy lecithin (emulsifier) | 0.3 g | 0.3% | RM-04 | `[ FILL ]` |
| 5 | Vanilla `[ FILL: extract / powder / none ]` | `[ FILL: ___ g ]` | `[ FILL ]` | RM-05 | `[ FILL ]` |

**Scale-up for one production batch of 2,000 bars:**

| Component | Per bar | × 2,000 | + process loss `[ FILL: ___% ]` | **Order quantity** |
|---|---|---|---|---|
| Couverture | 98.0 g | 196.0 kg | kg | `[ FILL ]` kg |
| Extract | 2.0 g | 4.00 kg | kg | `[ FILL ]` kg |
| Cocoa butter | 1.5 g | 3.00 kg | kg | `[ FILL ]` kg |
| Lecithin | 0.3 g | 0.60 kg | kg | `[ FILL ]` kg |

> **Mould / tooling — CONFIRMED (FGC-DIM-001):** 10-cavity, **2 × 5** grid,
> **bar 128 × 78 × 10 mm**, 3 mm nominal border (34.5 × 22.0 × 10 mm cavities),
> circular emblem emboss. **Mould material is PC (polycarbonate) plastic, not
> steel.** A test pour of 87% couverture + extract weighs **100 g per bar**.
> PC consequences: food-grade only with a food-contact declaration; observe the
> mould's rated temperature; record and retire at the rated cycle limit; no
> abrasive or chlorinated cleaning; store flat and cool; **buy multiple mould sets
> — one 10-cavity mould needs ~17 working days for 2,000 bars** (FGC-DIM-001 §2.4).
> Mould ownership: LLC property, marked, returned on termination.
>
> **Note on the extract:** 4 kg is the theoretical requirement. Buy
> `[ FILL: ___ ]` kg to cover loss, retained samples and a re-run margin.
> The extract is the single most expensive line — do not let the factory
> over-issue without a weighing record.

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

## 3.2 RM-02 — Lion's mane extract (the product's reason to exist)
| Parameter | Requirement | AC |
|---|---|---|
| Species | *Hericium erinaceus* only | identity test |
| Part | **100% fruiting body / 子實體** | supplier declaration + test |
| **Banned outright** | **菌絲體 mycelium, myceliated grain, maltodextrin, starch, dextrin, any carrier or filler** | declaration + alpha-glucan test |
| Extraction | 8:1 dual extract (water + ethanol) **stated in writing** | supplier letter |
| Particle size | milled, **<30 µm**, no grittiness in finished bar | sieve / sensory |
| β-glucan | measured, **named method stated** (e.g. Megazyme enzymatic) | COA |
| Alpha-glucan / starch | reported — proves no grain filler | COA |
| Heavy metals | Pb / Cd / As / Hg reported | COA |
| Microbiology | TPC, yeast & mould, E. coli, Salmonella | COA |
| Pesticides | multi-residue screen | COA |
| COA | per drum, dated, lab named, **delivered before production** | document check |

> 🔒 **If the supplier will not state the 8:1 ratio in writing, assume 1:1 — which
> makes the dose 2 g total and the claim worthless.** No ratio letter, no order.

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
| Cd, Pb (finished bar) | `[ FILL: limits ]` | `[ FILL: accredited lab ]` |
| As, Hg | `[ FILL: limits ]` | same |
| β-glucan | reported **with named method** | same |
| TPC / yeast & mould | `[ FILL ]` | same |
| E. coli / Salmonella | absent | same |
| Pesticides | pass | same |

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
`Zero psilocybin · Zero anamita muscaria · Zero added caffeine`
`[ FILL: confirm final wording with regulatory review ]`.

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
`[ FILL: EXW / FOB Taichung / CIF ___ / DAP ___ / DDP ___ ]`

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
3. Certificate of Origin — Taiwan
4. Air waybill / bill of lading
5. Factory's FDA food facility registration number + US agent
6. Extract COA + finished-bar COA per batch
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
| Taiwan business tax 5% | `[ FILL ]` |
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
| Extract supplier or ratio | Buyer + new COA | full batch |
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

# APPENDIX D — OPEN ITEMS (`[ FILL ]` SUMMARY)
Cacao % decision (§0) · shelf life · batch size · temper index · particle-size
gauge · deposit tolerance · bloom % limit · heavy-metal limits · accredited lab ·
sampling plans · incoterm · mode and routing · insulation trigger · melt
guarantee policy · QR scheme confirmation · landed cost table.

**Nothing in Appendix D can stay blank past the first production run.**

---

## Sources
- Locked formulation and process: project source documents (not published).
- Quotation [QUOTATION REFERENCE], [SUPPLIER LEGAL NAME]
- internal reference (OEM clauses), internal reference (spec, price, COGS), internal reference (factory pack),
  the brand guide (packaging and labelling rules), internal reference (name).
