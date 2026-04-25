# College Plan

A comprehensive Claude plugin for understanding and navigating college loans, written for a parent helping a child finance higher education. Reference-depth skills with bundled Python calculators.

## Installation

There are two ways to install:

**1. From this GitHub repo (Claude Code):**

```
/plugin marketplace add ujjalcal/curious-college
/plugin install college-plan@curious-college
```

**2. From a `.plugin` file (Cowork or Claude Code):**

Download the `college-plan.plugin` file from the [Releases](https://github.com/ujjalcal/curious-college/releases) page, open it in Claude, and click "Install plugin".

Either way, all seven skills register at once and activate automatically based on your questions — no need to invoke them manually.

## What's inside

Seven skills, designed to work together:

**`college-loan-types`** — The four loan products: Direct Subsidized, Direct Unsubsidized, Parent PLUS (with new 2026 caps), and private student loans. Eligibility, limits, rates, fees, when each makes sense.

**`loan-math`** — Compound interest, capitalization, amortization, payment plans. Includes five working Python calculator scripts:
- `payment_calculator.py` — monthly payment + total cost
- `amortization.py` — full month-by-month schedule (CSV output, supports extra payments)
- `capitalization.py` — projects how much you save by paying interest while in school
- `idr_estimator.py` — RAP, IBR, PAYE, ICR monthly estimates
- `compare_loans.py` — side-by-side comparison including origination fees

**`college-loan-news`** — Research workflow for current student loan policy. Trusted-source hierarchy, time-sensitive items, and how to answer "did anything change with X?".

**`loan-repayment-forgiveness`** — Standard, Graduated, Extended, IBR, PAYE, ICR, the new Repayment Assistance Plan (RAP), PSLF, Teacher Loan Forgiveness, IDR forgiveness, consolidation vs refinancing.

**`fafsa-financial-aid`** — FAFSA, the Student Aid Index (SAI), CSS Profile, Pell Grant eligibility, custodial-parent rules, comparing aid offers, Special Circumstances appeals, asset planning.

**`loan-alternatives`** — Scholarships, grants, work-study, 529 plans, in-state vs out-of-state, military benefits, employer tuition, dual enrollment, AP credit, ROI framework. Use *before* borrowing.

**`default-deferment-hardship`** — Deferment vs forbearance, default, rehabilitation, consolidation out of default, wage garnishment, tax offset, Social Security garnishment, bankruptcy, discharges.

## How the skills compose

A typical college-financing conversation pulls from multiple skills in sequence:

```
"Starting college planning"
  → loan-alternatives          (free money first, ROI framework)
  → fafsa-financial-aid        (file FAFSA)
  → college-loan-types         (which loans, in what order)
  → loan-math                  (run actual numbers)

"Kid is graduating, what plan do we pick?"
  → loan-repayment-forgiveness (compare plans)
  → loan-math                  (estimate IDR payment)

"Lost my job and can't pay PLUS"
  → default-deferment-hardship (immediate options)
  → loan-repayment-forgiveness (consolidate to ICR)

"Did anything change with PSLF?"
  → college-loan-news          (current state)
  → loan-repayment-forgiveness (interpret for situation)
```

The plugin is designed so you don't have to know which skill to ask — Claude routes automatically based on your question.

## A note on the 2026 federal landscape

These skills reflect the federal student loan landscape as of early 2026, including:

- **One Big Beautiful Bill Act (OBBBA):** Effective July 1, 2026 — Parent PLUS capped at $20K/year and $65K lifetime per dependent; Graduate PLUS eliminated; legacy IDR plans phasing out for new borrowers in favor of the new Repayment Assistance Plan (RAP)
- **SAVE Plan ended:** Eighth Circuit ruling March 10, 2026 — ~7 million borrowers in administrative forbearance must transition by ~October 2026
- **PSLF rule changes:** Effective July 1, 2026 — narrow employer-disqualification rule, in active litigation
- **Existing borrowers:** grandfathered with sunset timelines on legacy plans

For anything time-sensitive, the `college-loan-news` skill triggers a fresh search before answering.

## Disclaimer

This plugin provides general educational reference material on college financing. It is not financial, legal, or tax advice. Federal loan rules and rates change. Verify specific facts at studentaid.gov and consult a qualified financial professional for advice tailored to your situation.

## License

MIT
