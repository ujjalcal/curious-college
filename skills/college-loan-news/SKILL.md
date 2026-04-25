---
name: college-loan-news
description: Research current news and policy developments on college loans — interest rate updates, court rulings, legislative changes, repayment plan status, forgiveness program updates, FAFSA changes. Use this skill whenever the user asks "what's the latest on student loans", "is SAVE plan still on", "did anything change with PSLF", "what are this year's loan rates", "is forgiveness still happening", or any question whose answer depends on news or policy that may have shifted recently. The federal student loan landscape has been unusually volatile in 2025-2026 (One Big Beautiful Bill, SAVE court rulings, PSLF rule revisions, Parent PLUS caps), so trigger this skill liberally for any time-sensitive question — even when the user just casually asks "what's going on with student loans".
---

# College Loan News & Policy — Research Workflow

This skill helps Claude give a parent the *current* state of student loan policy, which has been moving quickly. The 2025-2026 federal student loan landscape changed materially due to the One Big Beautiful Bill Act (OBBBA) and several court rulings. Information from even six months ago may be stale.

The mental model: federal student loan policy is now controlled by three layers — statute (Congress, e.g., OBBBA), regulation (Department of Education rulemaking), and litigation (courts pausing or vacating regulations). All three move on different timelines. A clean answer to "what's the rule today" requires checking all three.

## When to consult this skill

Use it for any question where the answer might have changed since training data cutoff:
- Current loan interest rates (set annually after May Treasury auction)
- Status of repayment plans (SAVE, PAYE, IBR, ICR, RAP)
- PSLF eligibility or rule changes
- FAFSA application status, deadlines, or formula changes
- Pell Grant maximum
- Parent PLUS caps and rules (post-July 2026 transition)
- Any pending forgiveness or relief program
- Court rulings affecting any loan or aid program
- Department of Education enforcement or staffing changes
- Major state-level programs (e.g., state grants, public university tuition policy)

If the question is about **how a loan type works in general** (not its current status), use `college-loan-types`. If it's **math**, use `loan-math`.

## Research workflow

Always start with web search rather than memory. Do these in parallel for efficiency:

1. **Primary federal source** — search `studentaid.gov` and `ed.gov` (Department of Education) for the program in question
2. **Recent news** — search general news sources (NYT, WaPo, Reuters, AP, Yahoo Finance, NerdWallet, Forbes, Inside Higher Ed) for "student loan [topic] 2026"
3. **Policy advocacy / explanatory** — search TICAS (The Institute for College Access & Success), CRL (Center for Responsible Lending), New America, NASFAA for context on what changes mean
4. **Legal status** — for anything involving a court case, search PACER summaries or law-firm blogs (Tate Law, etc.) and confirm the docket status

Cross-check at least two independent sources before stating a current rule. If sources disagree, surface the disagreement to the user rather than picking one.

## Trusted source hierarchy

When sources conflict, prefer in this order:

1. **studentaid.gov and FSA Partners knowledge base** (fsapartners.ed.gov) — the operational source of truth for what servicers are actually doing
2. **Federal Register / Department of Education press releases** — for finalized rules
3. **Congress.gov and CRS (Congressional Research Service) reports** — for statutory changes
4. **NASFAA, TICAS, CFPB** — high-quality interpretive sources
5. **Major reputable financial news** — for breaking news (Reuters, AP, NYT, WaPo, Bloomberg)
6. **Personal finance sites** — NerdWallet, Bankrate, SavingforCollege, Forbes Advisor — useful for synthesized takes but verify against primary sources before stating as fact
7. **Servicer announcements** — Nelnet, MOHELA, EdFinancial — for operational specifics

Be cautious with: Reddit threads, individual blog posts, social media, and YouTube — these can be timely but quality varies wildly.

## Time-sensitive items as of early 2026

These are the live issues a parent is most likely to ask about. When researching, lead by checking the latest status of each.

### Federal loan interest rates

Federal rates reset July 1 each year based on the May 10-year Treasury auction. The 2025-26 rates are:

- Direct Subsidized / Unsubsidized (undergrad): **6.39%**
- Direct Unsubsidized (grad): **7.94%**
- PLUS (parent or grad): **8.94%**

Origination fees: 1.057% on Sub/Unsub, 4.228% on PLUS.

The 2026-27 rates will be announced in late May 2026. For projections before then, search "Direct Loan rate projection 2026-27" or check Mark Kantrowitz's writings on tamingthehighcostofcollege.com.

### SAVE Plan — ended

The Saving on a Valuable Education (SAVE) plan was ended permanently by an Eighth Circuit ruling on March 10, 2026. Approximately 7 million borrowers in SAVE administrative forbearance need to transition to a new plan. Beginning July 1, 2026, federal servicers will notify borrowers they have 90 days to choose a new plan or be auto-enrolled in Standard Repayment.

For current status, search "SAVE plan transition timeline" and check studentaid.gov/announcements-events/idr-court-actions.

### Repayment Assistance Plan (RAP) — new

Created by OBBBA, RAP is the new income-driven plan available starting July 1, 2026 for new borrowers. Old IDR plans (PAYE, ICR, IBR) are phasing out for new borrowers but continue for existing borrowers under sunset rules. RAP details: payments 1-10% of discretionary income on a sliding scale, 30-year forgiveness term.

### PSLF rule changes — effective July 1, 2026

The October 2025 final rule excludes employers found to have a "substantial illegal purpose" (e.g., supporting terrorism, aiding illegal immigration). The Department estimates fewer than 10 employers per year disqualified. Multiple lawsuits filed by states, nonprofits, and unions are pending. Payments still count until ED formally determines an employer ineligible.

Check the litigation status with each query — this is in active flux.

### Parent PLUS — new caps July 1, 2026

- $20,000 annual cap per dependent
- $65,000 lifetime cap per dependent
- Existing borrowers grandfathered for 3 years or remainder of student's program

Pre-OBBBA, Parent PLUS was capped only at Cost of Attendance minus other aid. This is a major reduction.

### Graduate PLUS — eliminated for new borrowers

Effective July 1, 2026. Graduate students will need to use private loans for amounts above the $138,500 unsubsidized aggregate.

### FAFSA / SAI

The FAFSA Simplification Act fully implemented for 2024-25; the Student Aid Index (SAI) has replaced Expected Family Contribution (EFC). 2025-26 Pell Grant maximum: $7,395 (unchanged). 2026-27 amounts and formula tweaks should be checked against fsapartners.ed.gov.

### Forgiveness programs (broader)

Biden-era one-time relief programs (income-driven account adjustment, Borrower Defense, Total and Permanent Disability automation) have evolved under the new administration. For any specific forgiveness question, search for the program name + "2026" and check both ED announcements and lawsuits challenging or defending the program.

## Reporting findings to the parent

When you give a news answer, structure it like this:

1. **Headline finding** — one sentence on the current state ("SAVE Plan ended March 2026; transitions begin July.")
2. **What it means for them** — practical impact in their situation
3. **What's still uncertain** — pending litigation, unannounced rules, transition mechanics
4. **What to monitor** — specific source they can check (studentaid.gov subscription, X account, advocacy newsletter)
5. **Sources** — links to authoritative sources for the claims

Avoid overstating certainty. The current environment is unusually fluid — be willing to say "this could change in the next 6 months."

## Searches that consistently work

For frequent questions, these query patterns return high-signal results:

- `"student loan" [program name] status [year]` — for any program's current state
- `studentaid.gov [topic]` — to find primary source docs
- `nasfaa.org [topic] [year]` — for financial-aid-officer interpretive guidance
- `[program] court ruling [year]` — for litigation status
- `[program] lawsuit settlement [year]` — for pending or final settlements
- `Federal Register [program]` — for rulemaking status
- `Mark Kantrowitz [topic]` — for one of the most reliable independent analysts

## Avoid these information traps

- **Old NerdWallet/Forbes pages with stale dates** — many evergreen pages keep the URL but rates inside are outdated. Always check the "last updated" date on personal finance pages.
- **Servicer pages that haven't caught up** — some servicer FAQ pages still describe the old SAVE plan as if it's active. studentaid.gov is more current.
- **Press releases without follow-through** — an executive order or proposed rule isn't the same as an active rule. Check whether it's been finalized, implemented, or enjoined.
- **Forecasts presented as facts** — "the 2026-27 PLUS rate will be 8.82%" is a *projection* until ED publishes the official notice. Mark projections clearly.

## Ongoing monitoring sources for the parent

Suggest these so the family can stay current themselves:

- **studentaid.gov** — sign up for email updates
- **Federal Student Aid on X (Twitter)** — @FAFSA
- **CFPB Student Loan Ombudsman** — consumerfinance.gov/data-research/research-reports/
- **NASFAA Today's News** — daily roundup for financial aid professionals
- **TICAS newsletter** — student-debt advocacy with policy explainers
- **The Institute for Student Loan Advisors (TISLA)** — free advice and litigation trackers

When any of these has a major announcement, that's worth re-checking with this skill.
