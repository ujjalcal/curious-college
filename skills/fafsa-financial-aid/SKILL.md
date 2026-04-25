---
name: fafsa-financial-aid
description: Reference guide to FAFSA, the Student Aid Index (SAI), CSS Profile, and how to read and compare college financial aid offers — for parents helping a child apply for college aid. Use this skill whenever the user mentions FAFSA, financial aid, SAI, EFC, Pell Grant, aid offer, aid letter, award letter, financial aid appeal, special circumstances, divorced parents FAFSA, custodial parent rules, asset reporting, or asks "how do we apply for aid", "what's our SAI", "is this a good aid package", "can we appeal our aid offer", "should we hide assets", or anything about getting financial aid for college. Reflects the FAFSA Simplification Act and the SAI methodology that replaced EFC in 2024-25.
---

# FAFSA & Financial Aid — Reference

This skill helps a parent navigate the federal financial aid system: filing the FAFSA correctly, understanding what the Student Aid Index (SAI) is and what affects it, reading and comparing aid offers from multiple schools, and using the appeal process effectively.

The mental model: financial aid is awarded by *schools*, not the federal government, but the federal government runs the eligibility calculation (FAFSA → SAI) that schools use as their starting point. The federal program controls Pell Grants, Direct Loans, and federal work-study; everything else (institutional grants, merit aid, state grants) is awarded by the school using a mix of FAFSA data, the CSS Profile (at ~200 selective schools), and their own institutional priorities.

## When to consult this skill

Use it whenever the conversation involves:
- Filing the FAFSA — when, how, what info to gather
- Understanding the SAI and what makes it move
- Asset and income reporting — what counts, what doesn't, what to do before filing
- Custodial parent / divorced or separated parent rules
- The CSS Profile (separate from FAFSA, used by ~200 selective schools)
- Reading or comparing aid offers from multiple schools
- Special Circumstances appeals (income drop, medical, job loss)
- Professional Judgment requests
- Verification — the IRS-data-import process and what triggers a verification audit
- Aid renewal — what changes year to year

For loan products themselves, route to `college-loan-types`. For repayment, route to `loan-repayment-forgiveness`.

## FAFSA timeline (academic year 2026-27 example)

- **October 1, 2025:** FAFSA opens for 2026-27 (sometimes delayed — recent years have been late by weeks/months due to system rebuilds)
- **November-December 2025:** Most early-action and ED deadlines pass; submit ASAP for best institutional aid
- **February-March 2026:** Common state grant deadlines (varies by state — some are very early)
- **June 30, 2026:** Federal FAFSA deadline for 2025-26 (deadline for 2026-27 is June 30, 2027)
- **September 2026:** Verification deadlines

**Key heuristic:** File as close to October 1 as possible. Schools often distribute institutional grants on a first-come basis, and many state grants have hard early deadlines.

## What FAFSA needs

**Identifiers:**
- FSA ID for both student and **each contributor** (parent, stepparent, both biological parents in some configurations)
- Social Security Numbers (or ITIN for non-citizen contributors who file taxes)

**Tax data:**
- Prior-prior-year tax return (e.g., 2024 return for 2026-27 FAFSA)
- Filed via the IRS Direct Data Exchange (DDX) — the FAFSA pulls tax data automatically with consent
- W-2s and 1099s if Direct Data Exchange isn't possible

**Asset data (as of date of filing):**
- Cash, savings, checking
- Investment values: brokerage, real estate (other than primary home), 529s for student
- Business / farm value (small-business and family farm assets are now reportable under the new SAI methodology — major change from EFC era)
- **NOT reported:** primary home equity, retirement accounts (401k, IRA, Roth), life insurance cash value, personal property, cars

**Other:**
- Family size (under SAI: number reported on tax return; tighter than the old "household size" definition)
- Number in college (under SAI methodology, this **no longer reduces SAI** for siblings — major change from EFC era; see below)
- Special circumstances notes if applicable

## The Student Aid Index (SAI)

The SAI replaced the Expected Family Contribution (EFC) starting with the 2024-25 academic year. Three big changes from EFC:

1. **SAI can be negative** (down to −1500). A negative SAI means very high need; schools and the federal government may award more aid.
2. **Number of children in college no longer reduces SAI.** This was a major loss for families with multiple kids in college simultaneously. Some schools still consider this in institutional aid calculations, but the federal SAI itself does not.
3. **Small business and family farm assets now count.** Pre-FAFSA Simplification, businesses with under 100 employees and family farms were excluded. Now they're reportable assets.

### How SAI is calculated (rough mental model)

The formula is intricate, but conceptually:

```
SAI = (Parent Contribution from Income)
    + (Parent Contribution from Assets)
    + (Student Contribution from Income)
    + (Student Contribution from Assets)
    − (Allowances and Adjustments)
```

**Parent income contribution:** Roughly 22-47% of "Available Income" (AGI + untaxed income − allowances) in graduated brackets. Marginal rate hits 47% at about $40k of available income.

**Parent asset contribution:** 5.64% of "available assets" (assets − asset protection allowance). The asset protection allowance varies by parent age but is substantially reduced from EFC days.

**Student income contribution:** 50% of student income above $11,510 (2025-26 income protection allowance — adjusts annually).

**Student asset contribution:** 20% of student-owned assets (including UTMA/UGMA accounts and 529s where the student is owner). This is one of the biggest planning levers — student-owned 529s and UTMA accounts hit aid harder than parent-owned accounts.

## Pell Grant eligibility

Pell Grant is the largest federal grant. Awards range from **$740 to $7,395** for 2025-26.

Three eligibility paths under FAFSA Simplification:

1. **Maximum Pell ($7,395):** household income at or below 175% of poverty line for single parents; 225% for two-parent households. Roughly: AGI under $30K-$50K depending on family size and structure.
2. **Minimum Pell ($740):** household income up to 275% of poverty (single parent) or 325% (two-parent).
3. **SAI-calculated Pell:** Pell = Maximum Pell − SAI, rounded to nearest $5. Available between minimum and maximum thresholds.

Pell is per-academic-year and prorated by enrollment intensity (full-time vs. half-time vs. less). Lifetime Pell limit: 12 full-time semesters (LEU = 600%).

## CSS Profile

Used by ~200 selective private universities (and a handful of selective publics) for *institutional* aid only. Federal aid is FAFSA-only.

Major differences from FAFSA:
- **Includes home equity** in primary residence (with a cap, often 1-1.5× income)
- **Includes retirement accounts** in some calculations
- **Asks about the non-custodial parent** in many cases (FAFSA does not under SAI rules)
- **Includes more detail** on small business, real estate, medical expenses
- **Requires documentation** like prior 2 years of tax returns, sometimes worksheets
- **Costs $25 application fee + $16 per school** (waivers available)

If the student is applying to schools that require CSS Profile, file both FAFSA and CSS. The CSS Profile typically generates a higher expected family contribution than FAFSA's SAI because it counts more assets — but the schools that use it usually have larger institutional aid budgets to offset.

Find which schools require CSS Profile: cssprofile.collegeboard.org → "Participating Institutions".

## Custodial parent rules under FAFSA Simplification

Under the new SAI methodology, the rule for divorced or separated parents has changed:

- **Old EFC rule:** parent with whom student lived most in past 12 months
- **New SAI rule:** parent who provided **more than half of financial support** in past 12 months

This is documentable (tax returns, custody arrangements, financial records). If parents share equal custody, the higher-income parent is often (but not always) the right answer.

**If the custodial parent has remarried,** stepparent income and assets must be included even if the stepparent has no obligation under state law to pay for college.

**Non-custodial parent on FAFSA:** generally not asked. (CSS Profile schools often ask separately via Non-Custodial Profile.)

## Reading and comparing aid offers

A typical aid offer letter has the following components, but they're presented inconsistently across schools — read carefully:

**Cost of Attendance (COA):**
- Tuition + fees
- Room + board (or estimated off-campus living)
- Books + supplies + transportation
- Personal expenses
- COA is the cap on total federal aid the student can receive

**Gift aid (free money):**
- Federal Pell Grant
- Federal SEOG (smaller need-based grant)
- State grants
- Institutional scholarships and grants (need-based or merit)
- Outside scholarships

**Self-help aid:**
- Federal Direct Subsidized Loan (the best loan)
- Federal Direct Unsubsidized Loan
- Federal Work-Study (requires student to work; not all earnings reduce future aid)
- Sometimes state work programs

**Loan options listed (not awarded):**
- Parent PLUS
- Private loan placeholders

**The number that matters: NET COST**
```
Net Cost = COA − Gift Aid (only)
```

Many schools confusingly present "net cost" as COA minus *all* aid including loans. Always recompute: cost minus only the *grants and scholarships*, not the loans. Loans are debt, not aid.

**Comparing two offers:**

| | School A | School B |
|---|---|---|
| Cost of Attendance | $58,000 | $42,000 |
| Pell | $5,000 | $5,000 |
| Institutional grant | $25,000 | $8,000 |
| Merit scholarship | $10,000 | $0 |
| **Total gift aid** | **$40,000** | **$13,000** |
| **Net cost** | **$18,000** | **$29,000** |

The "more expensive" school (A) is actually **cheaper** here because of stronger institutional aid. Sticker price is misleading.

Other considerations beyond first-year net cost:
- Will institutional aid renew at the same level? Many schools advertise "guaranteed renewal if GPA ≥ 3.0" — confirm in writing
- Does merit aid scale with cost increases over 4 years?
- Are there enrollment requirements (full-time only)?
- Is gap (between aid and COA) being covered with loans, work-study, or expected family contribution?

## Special Circumstances appeals (Professional Judgment)

If your family's current financial reality differs materially from the prior-prior-year tax return that drives FAFSA, you can request a Professional Judgment review by the school's financial aid office.

**Common acceptable reasons:**
- Job loss, layoff, reduction in hours
- Divorce or separation since tax year
- Death or disability of a parent
- Major one-time income (severance, capital gains, IRA conversion) that doesn't reflect ongoing situation
- Significant unreimbursed medical/dental expenses
- Cost of caring for an elderly parent or disabled family member
- Tuition paid for another child in private K-12 (sometimes considered)

**How to request:**
1. Contact the school's financial aid office directly — each school has its own form and process
2. Submit a written letter explaining the circumstances
3. Provide documentation: termination letters, divorce decree, medical bills, etc.
4. Include a request for what specific adjustment you're seeking (e.g., "use 2026 income instead of 2024")
5. Follow up — appeals can take weeks

**Realistic expectations:** Schools have wide discretion. They are more likely to grant appeals when the student is already enrolled and aid is below the EFC/SAI than for first-time admits. They are not required to grant any appeal. The aid office can adjust:
- Income figures
- Asset figures
- Cost of attendance (e.g., add medical expenses)
- Dependency status (rare)

But they cannot adjust the SAI formula itself or grant Pell beyond federal eligibility.

**Letter structure that works:**
```
1. Your name, student's name, SAID/student ID
2. Brief statement of the change (2-3 sentences)
3. Specific impact in dollars: "Our 2024 AGI of $145K does not reflect our 2026
   reality of $87K following my husband's layoff in November 2025."
4. Documentation list (attached)
5. Specific ask: "We are asking that 2026 projected income be used for our SAI
   calculation, which we estimate would be approximately [X]."
6. Appreciation, contact info
```

## Verification — what triggers and how to handle

Each year, ~30% of FAFSAs are flagged for verification — the school must confirm certain data before finalizing aid. Triggers include random selection, inconsistent data, prior verification issues, or use of the IRS Data Retrieval / Direct Data Exchange.

If selected, the school will request:
- Tax transcript or signed copy of return
- Verification worksheet
- Sometimes: SNAP/TANF documentation, child support, household composition

**Tips:**
- Respond quickly — aid is held until verification clears
- Use the IRS DDX feature when filing — drastically reduces verification requests and errors
- If anything looks wrong, fix it on a FAFSA correction rather than only telling the aid office

## Asset and income planning (legitimate strategies)

Some pre-FAFSA-filing moves are legal, well-known, and significantly reduce SAI without raising red flags:

**Reduce reportable assets:**
- Pay down credit card debt or other consumer debt (debt is not deductible from assets, but cash is reportable; converting cash to debt reduction is asset-neutral on net worth but reduces FAFSA assets)
- Pay for legitimate, planned expenses (car repair, home maintenance, replacing appliances) before filing
- Maximize retirement contributions (retirement account assets are NOT reported)
- Contribute to a 529 owned by the *parent* (better than student or grandparent)

**Avoid:**
- Hiding income (illegal — the IRS DDX makes detection trivial)
- Transferring assets to others (creates gift tax issues + still detectable under PJ review)
- Last-minute 529 transfers across generations (special rules apply)

**Grandparent-owned 529 — the new rules:**
Pre-FAFSA Simplification, grandparent-owned 529 distributions counted as student income (highly punitive). Under the new SAI methodology, **distributions from any 529 are excluded from FAFSA student income reporting**. This is a big planning improvement: grandparents can pay tuition directly without reducing the student's aid.

## Common parent decision questions

**"Should we file FAFSA if we have high income?"**
Yes. Even if you won't qualify for need-based aid, filing FAFSA is required for federal Direct Loans (which any student can get regardless of income), some merit-based scholarships, and many state programs. Time investment: ~30 minutes. Always file.

**"Should we move money out of the student's name?"**
If timing allows, yes — student assets are assessed at 20% vs. parent assets at 5.64%. Consult a financial advisor; this is legitimate planning, not avoidance.

**"My ex-spouse refuses to provide info — what now?"**
For FAFSA: the custodial parent (the one providing >50% support) is the only required contributor. The other parent's info is generally not needed.
For CSS Profile schools: there's a Non-Custodial Profile, but most schools have a waiver process when there's been no contact or for documented domestic situations.

**"Do we have to report 529 plans?"**
529s owned by the parent → reported as parent asset (5.64% assessment).
529s owned by the student → reported as student asset (20% assessment).
529s owned by grandparents → not reported on FAFSA, AND distributions no longer count as student income (post-Simplification rule).

**"We already filed and the aid offer is bad. Is it worth appealing?"**
Yes if your circumstances have meaningfully changed since the tax year, or if a competing offer is significantly better and you can document it. Schools sometimes match aid from peer institutions. The downside of asking is essentially zero.

## Authoritative sources

- [studentaid.gov — Apply for Aid](https://studentaid.gov/apply-for-aid/fafsa)
- [studentaid.gov — Filling Out the FAFSA](https://studentaid.gov/apply-for-aid/fafsa/filling-out)
- [Federal Student Aid Handbook — SAI and Pell](https://fsapartners.ed.gov/knowledge-center/fsa-handbook/2025-2026/application-and-verification-guide/ch3-student-aid-index-sai-and-pell-grant-eligibility)
- [CSS Profile — College Board](https://cssprofile.collegeboard.org/)
- [Federal Student Aid — Verification](https://studentaid.gov/apply-for-aid/fafsa/review-and-corrections/verification)
- [Federal Student Aid — Special Circumstances](https://studentaid.gov/help-center/answers/article/professional-judgment)
