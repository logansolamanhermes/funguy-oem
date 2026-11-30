# The Fun Guy Chocolate — OEM Manufacturing Specification

An open, reusable **manufacturing specification framework** for functional
mushroom chocolate: how the bar is made, packed, tested and shipped, written so
a contract manufacturer can follow it line by line.

Published by **[Fungi Socolatae LLC](https://funguychocolate.com)** (trading as
The Fun Guy Chocolate) so that other small food brands — and their factories — can
start from a document that takes quality and labelling seriously instead of a
one-paragraph brief.

**Version 0.1 · framework, not final art.** Fields marked `[ FILL ]` are
deliberately blank: they are commercial and machine-specific decisions that only
the brand and its factory can make. Fields marked 🔒 are principle-level
decisions we consider non-negotiable for a product that claims a dose.

---

## What's in here

| File | What it is |
|---|---|
| [`spec/FGC-MPS-001-master-manufacturing-spec.md`](spec/FGC-MPS-001-master-manufacturing-spec.md) | The controlling specification: 18 sections from raw-material identity to landed cost |
| [`spec/FGC-MPS-001-decisions-worksheet.md`](spec/FGC-MPS-001-decisions-worksheet.md) | Every blank reduced to a decision, in cascade order, with owners |
| [`forms/FG-PO-001-purchase-order.md`](forms/FG-PO-001-purchase-order.md) | Purchase order template with quality and tooling terms attached |
| [`forms/FG-SPEC-001-product-spec.md`](forms/FG-SPEC-001-product-spec.md) | Finished-product specification sheet |
| [`forms/FG-SPEC-002-extract-spec.md`](forms/FG-SPEC-002-extract-spec.md) | Functional-mushroom extract specification |
| [`forms/quality-agreement.md`](forms/quality-agreement.md) | Quality agreement: standards, testing, acceptance, remedy ladder |

---

## The five principles behind it

1. **The dose is the product.** A milligram figure without a defined extract
   (species, plant part, extraction ratio, assay method) is marketing, not a
   specification. The extract section bans myceliated grain and carriers
   explicitly.
2. **No number prints before the lab returns.** Every specification, artwork and
   web page carries "awaiting report" until a real third-party COA exists.
3. **Bloom is measurable, not "normal".** The document replaces the standard
   factory disclaimer with a maximum bloom rate on arrival, plus retained samples
   so cause can actually be proven.
4. **Tooling belongs to the brand.** Moulds paid for by the buyer are the buyer's
   property — marked, returned, never used for another customer.
5. **Quality is a release gate, not an opinion.** Each acceptance criterion is
   pass/fail, with a remedy ladder: rework → credit → replacement → termination.

---

## The one decision in this document that is arithmetic, not taste

A 100 g bar built from 98 g of **85% couverture** plus 2 g of extract contains
**83.3%** cacao. So:

- printing **83%** is honest for that formulation; or
- buying **87% couverture** (98 × 0.867 = 85.0 g) makes **85%** honest.

Printing "85%" on 85% couverture is false, and it is the kind of error a label
audit catches. The framework forces the choice into the open at section 0 rather
than letting it be discovered after 2,000 cartons are printed.

---

## Using it

1. Read section 0 first. Decide the cacao figure.
2. Fill the **decisions worksheet** top to bottom — it is ordered by dependency.
3. Send the factory the specification, the product spec, the extract spec and the
   quality agreement. Ask them to state in writing any line they cannot meet
   **before** quoting.
4. Make a golden sample. Sign it. It becomes the definition of "correct".
5. No deposit before the manufacturing agreement, the IP assignment and the
   signed golden sample exist.

Adapt freely. If you improve a section, a pull request is welcome — this is more
useful as a shared baseline than as a private document.

---

## Scope and disclaimer

This is a **manufacturing and quality framework**, not legal, regulatory or
food-safety advice. Labelling requirements, permitted claims, import duties and
testing obligations differ by market and change over time; have the finished
document reviewed by a qualified regulatory professional in each market you sell
into. Figures left blank are blank on purpose — we are not telling you what your
cocoa should cost.

Commercial terms, supplier identities, pricing and internal strategy are **not**
published here and are not part of this repository.

---

## Licence

Documentation released under [CC BY 4.0](LICENSE) — use it, adapt it, credit
"The Fun Guy Chocolate OEM Specification" and link back. No warranty.
