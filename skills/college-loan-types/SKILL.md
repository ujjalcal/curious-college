---
name: college-loan-types
description: Reference guide to the four main college loan types — Direct Subsidized, Direct Unsubsidized, Parent PLUS, and private student loans — for parents helping a child pay for college. Use this skill whenever the user mentions student loans, college loans, federal vs private loans, Stafford loans, PLUS loans, subsidized vs unsubsidized, or asks "what kind of loan should we take out for college", "what's the difference between X loan and Y loan", "is a Parent PLUS loan a good idea", or anything about borrowing for undergraduate education. Also trigger when comparing loan offers, deciding who should be the borrower (parent vs student), or planning a financing stack across multiple loan types. Reflects the major 2026 changes from the One Big Beautiful Bill Act.
---

# College Loan Types — Reference

This skill helps a parent reason about the four loan products that finance most undergraduate education in the U.S.: **Direct Subsidized**, **Direct Unsubsidized**, **Direct Parent PLUS**, and **private student loans**. It also covers the July 1, 2026 changes from the One Big Beautiful Bill Act (OBBBA), which materially restructured Parent PLUS borrowing and the federal repayment menu.

The mental model to anchor on: federal student loans are the student's debt with consumer protections, Parent PLUS is the parent's debt with weaker protections, and private loans are bank debt with the fewest protections but sometimes the lowest rates for high-credit borrowers. Always exhaust subsidized → unsubsidized → other before reaching for PLUS or private.

## When to consult this skill

Use it whenever the conversation involves:
- Choosing or stacking loan types for an undergraduate
- Understanding what a financial aid offer's loan section actually means
- Deciding whether the parent or the student should be the primary borrower
- Comparing PLUS to private parent loans
- Reading about "Stafford" or "Direct" loans (Stafford is the old name)

If the question is about **repayment plans, forgiveness, or default**, route to `loan-repayment-forgiveness` or `default-deferment-hardship`. If it's about **math/interest/amortization**, route to `loan-math`. If it's about **FAFSA mechanics**, route to `fafsa-financial-aid`.

## Quick comparison

| Feature | Direct Subsidized | Direct Unsubsidized | Parent PLUS | Private |
|---|---|---|---|---|
| Borrower | Student | Student | Parent | Student (often w/ cosigner) or parent |
| Need-based | Yes | No | No | No |
| Credit check | No | No | Yes (adverse-credit screen) | Yes (full underwriting) |
| Government pays interest in school | Yes | No | No | No |
| Origination fee | ~1.057% (current) | ~1.057% (current) | ~4.228% (current) | Usually none |
| Fixed rate (2025-26) | 6.39% | 6.39% undergrad / 7.94% grad | 8.94% | Variable; ~4-16% based on credit |
| Annual cap | See limits below | See limits below | $20,000/yr (post 7/1/2026) | Cost of attendance |
| Forgiveness eligible | Yes (PSLF, IDR) | Yes (PSLF, IDR) | Limited (consolidation → IDR) | No |
| Discharged at death/disability | Yes | Yes | Yes | Usually no |

Rates above are for loans first disbursed July 1, 2025 – June 30, 2026. The 2026-27 rates will be set after the May 2026 Treasury auction. Origination fees are deducted from disbursement, so a $5,500 loan with 1.057% fee delivers $5,442 — important when budgeting actual cash to school.

## Direct Subsidized Loans — the best federal option

**What it is:** A federal loan to undergraduates with demonstrated financial need where the U.S. Department of Education pays the interest while the student is enrolled at least half-time, during the six-month grace period after leaving school, and during authorized deferments. After that, interest accrues normally.

**Why it matters:** No interest accrual during school is worth real money. On a $5,500 loan at 6.39% for four years in school, the government effectively pays ~$1,400 in interest the borrower would otherwise owe.

**Eligibility:**
- Undergraduate only — graduate students cannot get subsidized loans
- Must demonstrate financial need per FAFSA (Cost of Attendance minus other aid minus SAI > 0 for sub portion)
- Must be enrolled at least half-time at a Title IV-eligible school
- 150% subsidized usage limit: cannot borrow subsidized loans for longer than 150% of the published length of the program (e.g., 6 years for a 4-year degree)

**Annual limits (combined sub+unsub, dependent undergrad):**
- Year 1: $5,500 (max $3,500 subsidized)
- Year 2: $6,500 (max $4,500 subsidized)
- Year 3+: $7,500 (max $5,500 subsidized)

**Aggregate limit (dependent undergrad):** $31,000 total, of which max $23,000 can be subsidized.

**Practical heuristic:** Always take the full subsidized amount offered before any other loan. There is essentially no scenario where it's the wrong choice.

## Direct Unsubsidized Loans — the workhorse

**What it is:** A federal loan to undergraduates and graduates that accrues interest from the day of disbursement, including during school. Interest is **simple** while accruing (does not compound monthly), but if unpaid it **capitalizes** (gets added to principal) at certain trigger events — most importantly when the loan enters repayment after the grace period.

**Eligibility:** No need test. Available to undergraduates (after subsidized cap is reached) and graduate/professional students.

**Annual limits — dependent undergrad** (combined sub+unsub):
- Year 1: $5,500 ($3,500 sub max)
- Year 2: $6,500 ($4,500 sub max)
- Year 3+: $7,500 ($5,500 sub max)

**Annual limits — independent undergrad** (or dependent whose parent was denied PLUS):
- Year 1: $9,500 ($3,500 sub max)
- Year 2: $10,500 ($4,500 sub max)
- Year 3+: $12,500 ($5,500 sub max)

**Aggregate limits:**
- Dependent undergrad: $31,000 total
- Independent undergrad: $57,500 total
- Graduate/professional: $138,500 total (includes undergrad balances)

**Capitalization trap to flag:** If interest is allowed to accrue throughout 4 years of school and then capitalize at repayment, the new principal is meaningfully larger than face value. On $27,000 of unsubsidized loans at 6.39% accumulated over 4 years in school, ~$5,000 of accrued interest can capitalize. The math skill (`loan-math`) handles the exact projection — recommend that families consider paying the interest while in school if cash flow allows, even $50/month, to prevent capitalization.

## Parent PLUS Loans — biggest 2026 change

**What it is:** A federal loan made directly to a parent of a dependent undergraduate. The parent is solely responsible for repayment; the student has no legal obligation. There is no income or asset test, but there is an "adverse credit" screen.

**Critical 2026 changes (effective July 1, 2026):**
- **NEW annual cap: $20,000 per dependent per year**
- **NEW lifetime cap: $65,000 per dependent**
- Existing PLUS borrowers (loans before 7/1/2026) can continue borrowing under the old "cost of attendance" rule for up to 3 more years or remainder of student's program, whichever is less

This is a major shift. Pre-2026, parents could borrow up to the full Cost of Attendance minus other aid — often $40,000+/year at private schools. Now there's a hard ceiling.

**Eligibility:**
- Biological or adoptive parent (or stepparent if on FAFSA) of a dependent undergraduate enrolled at least half-time
- Both parent and student must be U.S. citizens or eligible non-citizens
- Cannot have "adverse credit history": no current 90+ day delinquencies, no bankruptcies/foreclosures/repossessions/wage garnishments/tax liens/defaults/charge-offs in last 5 years, no student loan defaults
- If denied for adverse credit, options are: (a) appeal with documentation of extenuating circumstances, or (b) qualify with an endorser (cosigner) who has good credit and complete PLUS Credit Counseling

**Endorser nuances:** The endorser cannot be the student. The endorser is jointly liable. If the endorser later wants off the loan, the only release is the borrower paying it off or refinancing into a private loan.

**Rate and fees (2025-26):** 8.94% fixed + 4.228% origination fee (highest of all federal loans).

**Repayment notes for PLUS:**
- PLUS loans are NOT eligible for IDR plans directly. To access income-driven repayment, parents must consolidate into a Direct Consolidation Loan, which then qualifies only for the Income-Contingent Repayment (ICR) plan — and after July 2026, the new Repayment Assistance Plan (RAP) under OBBBA.
- PSLF eligibility requires consolidation first.
- Death/disability discharge: PLUS is discharged if either the parent borrower OR the student dies or becomes permanently disabled.

**When PLUS makes sense vs. doesn't:**
- Makes sense: parent has stable income, plans to pay it themselves, has run the math, school requires it to fill a gap, no better private rate available
- Red flags: borrowing more than the parent's annual income, no plan to repay, expecting student to "take it over later" (this requires a private refinance — not always feasible), parent is within 10 years of retirement and the payments would extend past retirement

## Private student loans

**What they are:** Loans from banks, credit unions, or fintech lenders (Sallie Mae, Earnest, College Ave, Citizens, SoFi, Discover, Nelnet Bank, etc.). Underwritten on credit. Typically require a creditworthy cosigner (usually a parent) for undergraduate borrowers.

**When to consider:**
- Parent has excellent credit (760+) and the resulting rate beats Parent PLUS — at 8.94% PLUS rate plus 4.228% origination, a private loan around 6-7% with no fee can win even after losing federal protections
- Cost of attendance gap exceeds the new $20,000 PLUS annual cap
- Parent is ineligible for PLUS (citizenship, adverse credit denial without endorser option)
- Student is independent and wants to be sole borrower without a cosigner (rare; high rates)

**When to avoid:**
- The student is the only borrower with no income/credit (rates will be punishing or denied)
- Parent's credit is mediocre (federal PLUS approves more leniently)
- Family expects to use forgiveness, PSLF, or income-driven repayment — not available on private
- Student's career path has earnings volatility (federal protections matter more than rate)

**Variable vs. fixed rate:** Most private lenders offer both. Fixed is safer; variable starts lower but can rise. For a 10-year payoff, a 1-2% rate difference compounds meaningfully — but the risk of variable repricing in a rising-rate environment can erase those savings.

**Cosigner release:** Many private lenders advertise cosigner release after 24-48 months of on-time payments. Read the fine print: actual release rates are reportedly low (often under 5%). Plan as if the cosigner is on the loan for its entire term.

**Lender shopping:** Always get multiple quotes. Soft-pull rate checks at 3-5 lenders before any hard pull. Cosigning a loan creates a hard inquiry on the cosigner's credit and adds to their debt-to-income ratio.

## Recommended borrowing order

For a typical dependent undergraduate family, the priority stack is:

1. **Free money first:** scholarships, grants, Pell (if eligible), institutional aid, work-study
2. **Direct Subsidized** to the annual cap (best rate, government pays in-school interest)
3. **Direct Unsubsidized** to the dependent undergrad cap (federal protections, IDR access)
4. **Then either:**
   - **Parent PLUS** if the parent's credit makes private borrowing more expensive AND family wants federal protections AND borrowing fits within the new $20,000/year cap
   - **Private loan in parent's name** if the parent has 740+ credit and a private lender beats the all-in PLUS cost (rate + 4.228% fee)
   - **Private loan with parent as cosigner** if private terms beat PLUS and the family is comfortable with no federal safety net

Always run the numbers. The `loan-math` skill has scripts that compute the all-in cost (rate + origination + accrued interest) of each option for direct comparison.

## Common parent decision questions

**"Should the loan be in my name (PLUS) or my child's name (cosigned private)?"**
PLUS keeps it the parent's debt forever (no federal mechanism to transfer). Cosigned private loans can sometimes be released to the student alone after a few years of on-time payments. If the goal is for the student to take it over after graduation, a cosigned private loan is structurally cleaner — but watch the fine print on release.

**"Why is the PLUS origination fee so high?"**
Statutory. The 4.228% gets deducted from each disbursement, so a $20,000 PLUS loan only delivers ~$19,154 to the school. The borrower repays interest on the full $20,000. Effective APR is meaningfully higher than the headline rate.

**"My credit is excellent — should I just use a HELOC instead?"**
Sometimes. HELOC rates can beat PLUS, and HELOC interest may be tax-deductible for primary-residence improvements (not education). But HELOCs are secured by your home — default consequences are losing the house, not just credit damage. Most planners argue against putting the family residence at risk for education costs even when the math seems favorable.

**"The school added a Parent PLUS loan to our aid package — does that mean we're approved?"**
No. The school is showing what's available, not what's approved. The parent must apply at studentaid.gov, pass the adverse credit screen, and sign a Master Promissory Note. Not applying or being denied does not automatically convert to private — the family has to actively choose another path.

**"Can my child refinance our Parent PLUS into their own name later?"**
Yes, via private refinancing — several lenders (Earnest, Laurel Road, ELFI, SoFi) market parent-loan-takeover products. The student must qualify on income and credit alone. This converts federal PLUS to private debt, surrendering any federal protections, IDR, and PSLF eligibility. Run the math carefully and only pull the trigger if the student has stable income and the rate savings are real.

## What changed in 2026 (for context)

The One Big Beautiful Bill Act (OBBBA), enacted in 2025, restructured federal student aid starting July 1, 2026:

- **Parent PLUS:** new $20K annual / $65K lifetime caps per dependent (was unlimited up to COA)
- **Graduate PLUS:** eliminated for new borrowers
- **Repayment plans for new borrowers:** only Standard Repayment and the new Repayment Assistance Plan (RAP); old IDR plans (PAYE, ICR, IBR variations) phased out
- **SAVE Plan:** ended permanently following March 10, 2026 federal appeals ruling; ~7M borrowers in administrative forbearance must transition to a new plan by 90 days after July 1, 2026 notification
- **Existing borrowers:** grandfathered for 3 years on old PLUS limits; existing IDR borrowers continue under prior rules with sunset timelines

These changes are still being operationalized by the Department of Education. For up-to-date status, route to the `college-loan-news` skill.

## Authoritative sources to cite

- [studentaid.gov — Loan Types](https://studentaid.gov/understand-aid/types/loans)
- [studentaid.gov — Interest Rates](https://studentaid.gov/understand-aid/types/loans/interest-rates)
- [Federal Student Aid Handbook — Annual and Aggregate Loan Limits](https://fsapartners.ed.gov/knowledge-center/fsa-handbook/2025-2026/vol8/ch4-annual-and-aggregate-loan-limits)
- [studentaid.gov — Parent PLUS](https://studentaid.gov/understand-aid/types/loans/plus/parent)
- [CFPB — Compare Student Loan Options](https://www.consumerfinance.gov/paying-for-college/)

When citing rates, always note the academic year of disbursement (rates are fixed at disbursement and do not change for the life of the loan, but they reset each July 1 for new disbursements).
