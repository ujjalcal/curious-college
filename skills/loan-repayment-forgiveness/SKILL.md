---
name: loan-repayment-forgiveness
description: Reference guide to federal student loan repayment plans (Standard, Graduated, Extended, IBR, PAYE, ICR, RAP) and forgiveness programs (PSLF, Teacher Loan Forgiveness, IDR forgiveness, Total and Permanent Disability discharge). Use this skill whenever the user mentions repayment, repayment plan, IDR, income-driven, PSLF, public service loan forgiveness, SAVE, PAYE, IBR, ICR, RAP, refinancing, consolidation, forgiveness, or asks "what's the best repayment plan for my kid", "should we consolidate", "should we refinance", "is PSLF still real", "what happens after graduation". Reflects the major July 1, 2026 changes from the One Big Beautiful Bill Act.
---

# Repayment Plans & Forgiveness — Reference

This skill helps a parent reason through what happens *after* college: choosing a repayment plan, navigating forgiveness eligibility, and deciding whether to consolidate or refinance. The federal repayment menu changed dramatically as of July 1, 2026 due to the One Big Beautiful Bill Act (OBBBA) — what's available depends on whether the borrower is a "new borrower" (first loan disbursed on or after 7/1/2026) or a "legacy borrower" (had loans before that date).

The mental model: federal repayment is a menu, not a single product. The right plan depends on income, balance, career, family size, and whether forgiveness is part of the strategy. The default is Standard 10-year — but it's almost never the optimal plan for a high-balance borrower. For a low-balance borrower or someone who can comfortably afford it, Standard 10-year is usually best because it pays the least total interest.

## When to consult this skill

Use it when the conversation involves:
- Choosing a repayment plan after graduation
- Comparing IDR plans
- PSLF eligibility, qualifying employment, qualifying payments
- Teacher Loan Forgiveness, NHSC, military forgiveness
- IDR-based forgiveness (20/25/30-year)
- Consolidation (federal Direct Consolidation)
- Refinancing (federal-to-private)
- What to do when a payment becomes unaffordable (route to `default-deferment-hardship`)

For loan types and how they're originated, route to `college-loan-types`. For payment math and exact calculations, route to `loan-math`.

## The plan menu

### For new borrowers (loans first disbursed on or after July 1, 2026)

Only two plans are available:

**Standard Repayment**
- Fixed monthly payment, 10-year term (or up to 25 with consolidation if balance ≥ $30K)
- Lowest total interest paid
- Highest monthly payment
- Default if borrower doesn't actively choose another

**Repayment Assistance Plan (RAP)** — the new IDR
- Monthly payment 1-10% of discretionary income on a sliding scale by income tier
- Discretionary income = AGI minus 100% of poverty line for family size (tighter than legacy IDR's 150% exclusion)
- Term: up to 30 years
- Forgiveness at end of term (taxable as income, generally)
- $50/month minimum payment guarantee — interest above that creates accruing balance

### For legacy borrowers (existing loans before July 1, 2026)

These plans remain available for legacy borrowers under sunset rules:

**Income-Based Repayment (IBR)**
- 10% of discretionary income (post-2014 borrowers) or 15% (pre-2014 borrowers)
- Discretionary income = AGI minus 150% poverty line
- 20-year forgiveness (post-2014) or 25-year (pre-2014)
- Payment never exceeds Standard 10-year amount

**Pay As You Earn (PAYE)**
- 10% of discretionary income (150% poverty exclusion)
- 20-year forgiveness
- Payment never exceeds Standard 10-year amount
- Closed to new enrollees as of mid-2024 but legacy users can stay

**Income-Contingent Repayment (ICR)**
- Lesser of (a) 20% of discretionary income (100% poverty exclusion), or (b) what a 12-year fixed payment would be, adjusted for income
- 25-year forgiveness
- The **only IDR available for consolidated Parent PLUS** — important for parent borrowers

**Saving on a Valuable Education (SAVE)** — ENDED
- Court ruling March 10, 2026 ended SAVE permanently
- ~7M borrowers in administrative forbearance need to transition by ~Oct 2026 (90 days after July 1, 2026 servicer notification)
- Forbearance time during litigation generally does NOT count toward IDR forgiveness, though some PSLF buyback options exist

**Graduated Repayment**
- Payment starts low (often interest-only) and increases every 2 years
- 10-year term (or up to 30 with consolidation)
- Total interest paid: somewhat higher than Standard
- Use when borrower expects significantly higher income in 4-6 years

**Extended Repayment**
- Fixed or graduated, 25-year term
- Requires $30,000+ in Direct Loans
- Much higher total interest, lower monthly payment
- Generally inferior to IDR for high-balance borrowers

## Plan-selection decision tree

Ask these questions in order:

**1. Is borrower pursuing PSLF?** → IDR plan required (specifically RAP for new borrowers; IBR or PAYE for legacy). PSLF requires 120 qualifying payments on an IDR plan while in qualifying public service employment.

**2. Is monthly Standard payment ≤ 8-10% of borrower's gross income?** → Standard 10-year. Pays least interest, done in 10 years.

**3. Does borrower have inconsistent income (gig, self-employed, commission)?** → IDR (RAP for new, IBR/PAYE for legacy). Recertifies annually based on latest tax return; payment adjusts to current income.

**4. Does borrower have very high debt-to-income (e.g., grad school debt > 1× income)?** → IDR for affordability; pursue forgiveness after 20-30 years if private-sector, or PSLF if eligible.

**5. Is this Parent PLUS debt?** → Default Standard 10-year. If unaffordable, consolidate to access ICR (the only IDR option for PLUS). Cannot use IBR/PAYE/RAP on PLUS without consolidation.

**6. Can borrower pay aggressively to be done in 5-7 years?** → Standard plan with extra payments; or refinance to private if rate savings > 1.5% and borrower has stable income.

## PSLF — Public Service Loan Forgiveness

Forgives the remaining balance on Direct Loans after 120 qualifying monthly payments while working full-time for a qualifying public service employer.

**Qualifying employer:**
- U.S. federal, state, local, or tribal government (any branch, any role)
- 501(c)(3) nonprofit organization
- Other nonprofit that provides qualifying public service (less common path)
- Military service
- AmeriCorps and Peace Corps service
- **NEW (July 2026):** ED can disqualify employers with "substantial illegal purpose" — narrow application (~10/year per ED estimates), but in active litigation. Multiple lawsuits pending.

**Not qualifying:**
- For-profit employers
- Partisan political organizations
- Labor unions (except as direct nonprofit employer)
- Self-employment

**Qualifying loan:**
- Direct Loans (Sub, Unsub, PLUS, Consolidation)
- FFEL and Perkins loans must be consolidated into Direct first
- Private loans — never qualify

**Qualifying payment:**
- Made on a qualifying repayment plan (any IDR plan, or Standard 10-year)
- For the full amount due, on time (or within 15 days)
- While employed full-time at a qualifying employer
- After October 1, 2007

**Critical operational details:**
- File the **Employment Certification Form (ECF)** annually and whenever changing jobs
- Use the **PSLF Help Tool** at studentaid.gov to track progress
- Payments made under SAVE forbearance generally do NOT count, but some borrowers may use **PSLF Buyback** to retroactively credit forbearance time — only after they've reached 120 *qualifying* months minus the buyback months
- A borrower at 119 qualifying payments + 1 short month is eligible to apply

**Tax treatment:** PSLF forgiveness is **federally tax-free** under current law. State tax treatment varies.

**For Parent PLUS borrowers:** PSLF requires consolidation into a Direct Consolidation Loan, then enrolling in ICR (the only IDR option for consolidated PLUS). The consolidation creates a new loan with a weighted-average rate; payment counter resets at consolidation. This is workable but more complex.

## IDR Forgiveness (non-PSLF)

Federal IDR plans forgive the remaining balance after 20-30 years of qualifying payments (varies by plan). Key facts:

- Term measured from repayment start, not loan origination
- Forgiven amount is generally **taxable as ordinary income** in the year of forgiveness — historically a major "tax bomb" risk. The American Rescue Plan made IDR forgiveness federally tax-free through end of 2025; status post-2025 is unclear and a borrower should plan for the tax bomb returning.
- State income tax on forgiveness varies
- Payments made under SAVE forbearance status — partial credit being negotiated with ED

For a typical $80,000 grad-school balance forgiven after 25 years on IDR, federal tax could be $15,000-$25,000 depending on income — borrower should budget for this.

## Teacher Loan Forgiveness

Up to **$17,500** forgiveness on Direct or FFEL loans for full-time teachers in low-income schools or educational service agencies for 5 consecutive complete academic years.

- Highly qualified math, science, or special education teachers in secondary schools: up to $17,500
- Other highly qualified teachers in elementary or secondary: up to $5,000
- Cannot stack the same years for both Teacher Loan Forgiveness and PSLF — choose one
- Direct Subsidized/Unsubsidized only; PLUS not eligible
- Strategic note: many teachers come out ahead pursuing PSLF instead, especially if balance > $17,500

## Other forgiveness paths

**Total and Permanent Disability (TPD) Discharge** — full discharge of federal loans for borrowers who cannot work due to disability, documented by VA, SSA, or physician.

**Death Discharge** — federal loans (including Parent PLUS) discharged on death of borrower; PLUS is also discharged on death of student.

**Closed School Discharge** — full discharge if school closes while borrower is enrolled or within 180 days of withdrawal.

**Borrower Defense to Repayment** — discharge for borrowers misled by their school. Highly contested under recent administrations.

**False Certification Discharge** — discharge if school falsely certified eligibility.

**Bankruptcy** — extremely difficult historically (must prove "undue hardship"), but recent court guidance has slightly opened the door. Specialized bankruptcy attorney required.

## Federal Direct Consolidation

Combines multiple federal loans into a single Direct Consolidation Loan with a weighted-average interest rate (rounded up to nearest 1/8 of 1%). Useful for:

- Bringing FFEL/Perkins loans into the Direct Loan program (required for PSLF)
- Bringing Parent PLUS into ICR eligibility
- Simplifying multiple loans into one payment
- Potentially restarting a loan term (extending repayment, reducing monthly payment)

**Consolidation pitfalls:**
- Resets the PSLF qualifying payment count to 0 unless using the limited consolidation waiver (case-by-case)
- Capitalizes any unpaid accrued interest at consolidation date
- Cannot consolidate private loans into a federal consolidation
- Cannot un-consolidate later (decision is permanent)

For a parent considering consolidation: only do it for a clear strategic purpose (PSLF eligibility, ICR access, simplification). Don't consolidate just to "lower the payment" — IDR plans achieve that without resetting forgiveness counters.

## Federal-to-private refinancing

Private lenders (Earnest, SoFi, Laurel Road, ELFI, Citizens, etc.) will refinance federal loans into a new private loan, often at a lower rate for high-credit borrowers.

**Pros:**
- Lower rate (potentially 2-4% lower for stable-income borrowers with 740+ credit)
- Choice of variable or fixed
- Can release cosigners on prior loans
- Can refinance Parent PLUS into student's name

**Cons (these are the deal-breakers):**
- Loses access to all IDR plans
- Loses PSLF eligibility forever
- Loses access to deferment/forbearance protections
- Loses death/disability discharge (most private lenders, though some now offer)
- Cannot un-refinance back to federal

**Decision rule:** Refinance federal to private only if **all** are true:
1. Rate savings ≥ 1.5% over remaining term
2. Borrower has stable income with low risk of disruption
3. Borrower has 6+ months of expenses in emergency savings
4. No realistic path to PSLF
5. No need for income-driven flexibility

**Parent PLUS refinance:** Several lenders offer products that refinance Parent PLUS into the student's name. This converts parent debt to student debt, which is what most parents want long-term. Requires the student to qualify on income alone — typically not feasible until 1-2 years after graduation. Loses all federal protections.

## How payments work mechanically

**Servicer assignment:** Federal loans are assigned to a servicer (Nelnet, MOHELA, EdFinancial, Default Resolution Group, etc.) that collects payments. Borrowers can find their servicer at studentaid.gov.

**Grace period:** Direct Sub/Unsub have a 6-month grace period after leaving school. Parent PLUS has no automatic grace, but parents can request a 6-month deferment after the student graduates or drops below half-time.

**First payment due:** Approximately 6 months after graduation (or 60 days after deferment ends for PLUS).

**Auto-debit discount:** 0.25% rate reduction on most federal loans for setting up auto-debit. Worth it.

**Income recertification:** IDR plans require annual income recertification (tax return or alternative documentation). Missing recertification often pushes borrower back to Standard plan and can capitalize interest.

## Common parent decision questions

**"My kid will be a public school teacher — what should we do?"**
Strong PSLF candidate. Get on an IDR plan from day 1, file ECF annually, plan for 10 years to forgiveness. After 10 years of qualifying payments, remaining balance is forgiven federally tax-free. Avoid consolidation unless absolutely necessary.

**"We took out Parent PLUS. Can my kid take it over after graduation?"**
Not via federal mechanism — federal PLUS debt stays in parent's name. Only path is private refinance into student's name once student qualifies on income, typically 1-2 years post-graduation. Run the math: losing federal protections must be worth it.

**"Should we pay off the loan ASAP or invest the money?"**
General rule: if the loan rate exceeds expected after-tax investment return, pay it off. At 6.39%, this is a close call vs. long-term equity returns. Many planners suggest splitting: continue minimum payments, contribute to retirement to capture employer match, then direct extra cash to highest-rate debt.

**"My kid took out $80K in unsubsidized for grad school and only earns $50K. What now?"**
IDR is the answer (RAP for new borrowers). Monthly payment will be a fraction of Standard. Plan for 20-25 year forgiveness, budget for tax bomb if non-PSLF. If career trajectory points up, IBR/PAYE/RAP will rise with income.

**"Is forgiveness real or political theater?"**
PSLF is statutory and unlikely to be repealed for existing participants. IDR forgiveness (20/25/30-year) is statutory and difficult to undo without congressional action. Broad cancellation programs (e.g., Biden's $10K-$20K plan) have been struck down or restructured. Treat broad cancellation as uncertain; treat PSLF and IDR forgiveness as foundational.

## Authoritative sources

- [studentaid.gov — Repayment](https://studentaid.gov/manage-loans/repayment)
- [studentaid.gov — Forgiveness, Cancellation, Discharge](https://studentaid.gov/manage-loans/forgiveness-cancellation)
- [studentaid.gov — PSLF](https://studentaid.gov/manage-loans/forgiveness-cancellation/public-service)
- [PSLF Help Tool](https://studentaid.gov/pslf/)
- [Federal Student Aid — Court Actions on IDR](https://studentaid.gov/announcements-events/idr-court-actions)

When citing rules, always note effective date — the July 1, 2026 transition matters.
