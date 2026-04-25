---
name: loan-math
description: Calculate the actual cost of college loans — interest accrual, capitalization, amortization schedules, payment plans, total cost over life of loan, and scenario comparisons. Use this skill any time the user asks "how much will I actually pay", "what's my monthly payment", "how much interest will accrue while my kid is in school", "is paying interest in school worth it", "what does this loan cost over 10 years vs 20 years", or wants to compare two loan offers, model paying extra, or project payoff dates. Trigger whenever the conversation involves loan amounts, interest rates, monthly payments, or amortization — even if the user just casually says "run the numbers". Bundles Python calculator scripts that produce exact figures and amortization tables.
---

# Loan Math — How College Loans Actually Cost

This skill helps a parent translate a loan offer into the real number that matters: total dollars paid back over the life of the loan. It covers the math of simple vs. compound interest, capitalization, amortization, and the major payment plans, plus bundled Python scripts that compute the answers exactly.

The big mental shift: a 6.39% rate on $27,000 over 10 years is *not* "$27,000 + 6.39% interest". The actual repayment on a 10-year standard plan is closer to $36,500. On a 25-year plan it can exceed $54,000. The math skill makes that visible *before* the family signs the Master Promissory Note.

## When to consult this skill

Use it any time the user asks about:
- Monthly payment amounts under different scenarios
- Total interest paid over the life of a loan
- Comparing two loan offers (rates, fees, terms)
- Whether to pay interest while in school
- Projected balance after capitalization at repayment start
- Effects of paying extra each month or paying off a year early
- Income-driven payment estimates
- Refinancing trade-offs

For policy/eligibility questions about loan types, see `college-loan-types`. For repayment plan eligibility rules, see `loan-repayment-forgiveness`.

## The four math concepts that matter

### 1. Simple vs. compound interest

Federal student loans accrue **simple daily interest** on the principal balance. The formula is:

```
Daily interest = (Principal × Annual Rate) / 365
```

So $5,500 at 6.39% accrues $0.96/day, or about $29.27/month. Simple interest does not "compound" while accruing — meaning today's accrued interest doesn't itself earn interest tomorrow.

**Important caveat:** While accruing, interest is simple. But once a payment is made or interest **capitalizes**, the math changes. Capitalization adds accrued interest to principal, and the new (larger) principal then accrues interest going forward — so capitalized loans behave compoundingly across capitalization events.

### 2. Capitalization — the silent cost amplifier

Capitalization is when accrued unpaid interest gets added to principal. Trigger events for federal loans:

- End of grace period (first repayment start)
- End of a deferment on unsubsidized loans
- End of forbearance (some plans)
- Switching out of certain IDR plans
- Loan consolidation (interest capitalizes at consolidation date)
- Default

**Worked example:** Student takes $27,000 in unsubsidized loans across 4 years (graduated $5,500/$6,500/$7,500/$7,500), all at 6.39%. Average balance over the 4 years is roughly $13,500. Interest accrued during school + 6-month grace ≈ $13,500 × 6.39% × 4.5 years = **$3,881**. At repayment start, that $3,881 capitalizes — new principal becomes $30,881, and 6.39% on $30,881 going forward.

The 2023 federal rule eliminated capitalization for many trigger events on Direct Loans, but it still happens at the end of grace and at consolidation, and capitalization is still common on private loans and Parent PLUS at certain transitions. Always check the loan's specific terms.

### 3. Amortization — the standard repayment formula

Standard federal repayment uses fixed monthly payments calculated by the amortization formula:

```
M = P × [r(1+r)^n] / [(1+r)^n − 1]
```

Where:
- M = monthly payment
- P = principal at start of repayment
- r = monthly interest rate (annual / 12)
- n = number of monthly payments (term in years × 12)

**Worked example:** $30,000 at 6.39% over 10 years (120 payments)
- r = 0.0639 / 12 = 0.005325
- M = 30,000 × [0.005325 × 1.005325^120] / [1.005325^120 − 1]
- M ≈ **$338.69/month**
- Total paid ≈ $40,643 (≈ $10,643 in interest)

Each payment splits between interest (on remaining balance) and principal. Early payments are mostly interest; later payments are mostly principal. The `amortization.py` script produces the full month-by-month table.

### 4. Origination fees — the upfront tax

Federal loans have origination fees that come out of disbursement, not added to the loan:

- Direct Sub/Unsub: **1.057%** (current)
- Parent/Grad PLUS: **4.228%** (current)

A $20,000 Parent PLUS loan disburses **$19,154** to the school. The borrower repays $20,000 plus interest. Effective APR on a 10-year repayment is about **0.5% higher** than the stated rate once you account for the fee.

When comparing PLUS to a private loan with no origination fee, always compute the **all-in cost**, not just the headline rate.

## Payment plans — what payments actually look like

The federal payment plan menu changed in 2026 due to the One Big Beautiful Bill Act. For new borrowers (loans first disbursed on or after July 1, 2026), the only options are **Standard Repayment** and the new **Repayment Assistance Plan (RAP)**. Existing borrowers retain access to legacy plans during a sunset period.

### Standard Repayment (default plan)

- Fixed monthly payment, 10-year term (or up to 30 with consolidation)
- Lowest total interest paid of any plan
- Highest monthly payment of any plan
- Use when borrower can afford it; this is the baseline

Math: straight amortization. The script `payment_calculator.py` computes payments for any principal/rate/term.

### Graduated Repayment (legacy borrowers only)

- Payment starts low (often interest-only for first 2 years) then steps up every 2 years
- Total term: up to 10 years
- Total interest paid: somewhat higher than standard
- Use when borrower expects significantly higher income in 4-6 years

### Extended Repayment (legacy)

- Fixed or graduated, up to 25 years
- Requires $30,000+ in Direct Loans
- Much higher total interest, lower monthly payment

### Repayment Assistance Plan (RAP) — the new IDR (post-July 2026)

Replaces SAVE/PAYE/ICR for new borrowers. Key parameters:

- Monthly payment = 1% to 10% of "discretionary income" (sliding scale by income tier)
- Discretionary income definition is tighter than legacy IDR (smaller exclusion)
- Term: up to 30 years before forgiveness
- Interest subsidy: borrower never owes more than $50/month if minimum payment doesn't cover interest, but the gap between the minimum and full interest accrual creates a balance that can persist

The RAP math is materially different from standard amortization — the script `idr_estimator.py` projects payments based on AGI, family size, and balance.

### Income-Based Repayment / PAYE / SAVE (legacy)

For existing borrowers who haven't been transitioned yet. Generally:
- Payment = 10% of discretionary income (15% under old IBR)
- 20-25 year forgiveness (taxable except during certain windows)
- SAVE was ended by court ruling March 2026 — borrowers in SAVE forbearance must transition by ~Oct 2026

### Income-Contingent Repayment (ICR)

The only IDR option for **consolidated Parent PLUS loans**. Calculation:
- Lesser of: (a) 20% of discretionary income, or (b) what a 12-year fixed payment would be, adjusted for income
- 25-year forgiveness term
- Higher monthly payment than other IDRs but the only path for PLUS

## Capitalization-prevention strategy

The single highest-leverage move a family can make on unsubsidized loans is **paying the interest while in school**. Even partial payment matters.

**Math example — pay full interest in school:**
- $27,000 unsubsidized over 4 years at 6.39%
- Pay $86/month average during school (interest only on growing balance)
- At repayment start, principal is still $27,000 (no capitalization)
- 10-year standard payment: $304/month, $36,495 total

**Without paying in-school interest:**
- Same $27,000, but $3,881 of interest capitalizes at repayment
- New principal: $30,881
- 10-year payment: $348/month, $41,749 total
- **Cost of not paying in-school interest: ~$5,200**

Even paying $25 or $50/month in school helps — the script `capitalization.py` runs this exact projection.

## How to use the bundled scripts

The skill includes Python scripts in `scripts/` that produce exact numbers and amortization tables. Run them with the `python` command. All scripts print human-readable output and are kept under 200 lines.

### `scripts/payment_calculator.py`

Computes monthly payment and total cost for fixed-payment loans.

```bash
python scripts/payment_calculator.py --principal 27000 --rate 6.39 --years 10
```

Outputs: monthly payment, total paid, total interest, effective APR if origination fee included.

### `scripts/amortization.py`

Generates a full month-by-month amortization schedule.

```bash
python scripts/amortization.py --principal 27000 --rate 6.39 --years 10 --output schedule.csv
```

Outputs: CSV with columns `month, payment, principal, interest, balance`. Useful when the parent wants to see exactly when the loan crosses 50% principal.

### `scripts/capitalization.py`

Projects in-school accrual and capitalization for unsubsidized loans.

```bash
python scripts/capitalization.py --disbursements "5500@year1,6500@year2,7500@year3,7500@year4" --rate 6.39 --grace_months 6
```

Outputs: total interest accrued during school, balance at capitalization, scenario comparison with and without in-school interest payments.

### `scripts/idr_estimator.py`

Estimates monthly payment under income-driven plans (RAP, IBR, PAYE, ICR).

```bash
python scripts/idr_estimator.py --plan RAP --agi 75000 --family_size 4 --balance 30000 --rate 6.39
```

Outputs: estimated monthly payment, projected payoff or forgiveness timeline, total paid.

### `scripts/compare_loans.py`

Side-by-side compare two or more loan offers including origination fees.

```bash
python scripts/compare_loans.py --loan "PLUS:20000:8.94:4.228:10" --loan "Private:20000:7.25:0:10"
```

Format: `Name:Principal:Rate%:OriginationFee%:Years`. Outputs all-in cost comparison.

## Decision rules of thumb

Use these as starting points, but always run the actual numbers with the scripts.

- **Pay in-school interest if:** family has any meaningful cash flow margin. Even $50/month over 4 years prevents most capitalization.
- **Choose 10-year over longer term if:** monthly payment fits comfortably. Each extra year adds ~$1,000-$2,000 in interest per $10K borrowed.
- **Choose IDR if:** payment exceeds 10% of student's expected income, or if pursuing PSLF.
- **Refinance federal to private if:** rate savings > 1.5% AND borrower has stable income AND no plans to use forgiveness AND comfortable losing federal protections.
- **Don't refinance if:** any of the above are no, OR borrower's career has earnings volatility.

## Common math pitfalls to flag

**"The rate is 6.39%, so 10 years means I pay 64% in interest, right?"**
No. Amortization means interest is calculated on the *remaining* balance, which decreases each month. On a 10-year standard plan at 6.39%, total interest is roughly **35% of principal**, not 64%. The `payment_calculator.py` script shows exact totals.

**"My loan is $30,000 and the monthly payment is $300, so I'll pay it off in 100 months."**
No. The monthly payment includes interest. On $30,000 at 6.39% with $300/month, payoff is closer to **130-140 months** because the first many payments are mostly interest.

**"If I pay double for 5 years, I'm done in 5 years."**
Not quite, but close. Doubling payment cuts term by more than half because each extra dollar reduces principal that would have accrued interest for years. The `amortization.py` script with `--extra_payment` flag shows the exact effect.

**"PLUS at 8.94% beats this private at 9.5%"**
Maybe. Add the 4.228% PLUS origination fee. If the loan is for $20,000, the PLUS effectively costs ~9.5% APR over 10 years. The private at 9.5% with no fee is a wash. Run `compare_loans.py`.

## Authoritative formulas reference

For Claude using this skill: when explaining or computing manually, use these exact forms.

**Simple daily interest:**
```
Daily Interest = (Outstanding Principal × Annual Rate) / 365
```

**Amortized monthly payment:**
```
M = P × [r(1+r)^n] / [(1+r)^n − 1]
```
where r = annual rate / 12, n = months.

**Total interest paid (amortized loan):**
```
Total Interest = (M × n) − P
```

**Capitalization adjustment:**
```
New Principal = Old Principal + Accrued Unpaid Interest
```

**Effective APR with origination fee** (closed-form approximation):
```
Effective APR ≈ Stated Rate + (Fee% × 2 / Term in years)
```
For 4.228% fee on a 10-year loan: ~0.85% bump over stated rate.

When asked to do real math, prefer running the scripts over computing inline — fewer rounding errors and produces auditable output the family can save.
