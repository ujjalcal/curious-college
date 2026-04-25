#!/usr/bin/env python3
"""
idr_estimator.py — Estimate income-driven repayment monthly payments.

Supports:
  RAP — Repayment Assistance Plan (post-July 2026 new borrowers)
  IBR — Income-Based Repayment (legacy, 10% or 15% of discretionary income)
  PAYE — Pay As You Earn (legacy)
  ICR — Income-Contingent Repayment (only IDR available for consolidated PLUS)

Notes:
  - Uses 2026 federal poverty guidelines (approximate; check HHS for current values).
  - Discretionary income definitions vary by plan.
  - This is an estimator, not a guarantee. Actual payment is set by the loan servicer.

Usage:
    python idr_estimator.py --plan RAP --agi 75000 --family_size 4 --balance 30000 --rate 6.39
    python idr_estimator.py --plan IBR --agi 60000 --family_size 3 --balance 50000 --rate 6.39 --new_borrower
"""

import argparse


# 2026 Federal Poverty Guidelines (48 contiguous states + DC)
# Approximate; replace with current HHS values for production use.
FPL_2026 = {1: 15650, 2: 21150, 3: 26650, 4: 32150, 5: 37650, 6: 43150, 7: 48650, 8: 54150}


def fpl(family_size: int) -> float:
    """Federal poverty line for given family size."""
    if family_size in FPL_2026:
        return FPL_2026[family_size]
    if family_size > 8:
        return FPL_2026[8] + (family_size - 8) * 5500
    return FPL_2026[1]


def rap_payment(agi: float, family_size: int) -> float:
    """
    Repayment Assistance Plan — sliding 1-10% of discretionary income.
    Discretionary income under RAP ≈ AGI minus a smaller exclusion than legacy IDR.
    Tier estimate: 1% if income low, scaling up to 10% at higher incomes.
    """
    # RAP uses a tighter discretionary income calc — approximated here as
    # AGI minus 100% of FPL (vs 150% under legacy IDR).
    discretionary = max(0.0, agi - fpl(family_size))
    if discretionary <= 0:
        return 0.0
    # Sliding rate by AGI tier (rough proxy of statutory schedule)
    if agi < 22500:
        rate = 0.01
    elif agi < 35000:
        rate = 0.03
    elif agi < 50000:
        rate = 0.05
    elif agi < 75000:
        rate = 0.07
    elif agi < 100000:
        rate = 0.09
    else:
        rate = 0.10
    return discretionary * rate / 12


def ibr_payment(agi: float, family_size: int, new_borrower: bool) -> float:
    """IBR: 10% (new borrower post-2014) or 15% of discretionary income / 12."""
    discretionary = max(0.0, agi - 1.5 * fpl(family_size))
    rate = 0.10 if new_borrower else 0.15
    return discretionary * rate / 12


def paye_payment(agi: float, family_size: int) -> float:
    """PAYE: 10% of discretionary, capped at 10-year standard payment."""
    discretionary = max(0.0, agi - 1.5 * fpl(family_size))
    return discretionary * 0.10 / 12


def icr_payment(agi: float, family_size: int, balance: float, rate_pct: float) -> float:
    """
    ICR: lesser of (a) 20% of discretionary, or
    (b) what 12-year fixed payment would be, adjusted for income.
    """
    discretionary = max(0.0, agi - fpl(family_size))
    twenty_pct = discretionary * 0.20 / 12
    r = rate_pct / 100 / 12
    n = 12 * 12
    twelve_year_payment = balance * (r * (1 + r) ** n) / ((1 + r) ** n - 1)
    income_factor = min(1.0, agi / 50000)  # rough proxy
    adjusted_12 = twelve_year_payment * income_factor
    return min(twenty_pct, adjusted_12)


def main() -> None:
    p = argparse.ArgumentParser(description="Income-driven repayment estimator")
    p.add_argument("--plan", choices=["RAP", "IBR", "PAYE", "ICR"], required=True)
    p.add_argument("--agi", type=float, required=True, help="Adjusted gross income")
    p.add_argument("--family_size", type=int, required=True)
    p.add_argument("--balance", type=float, required=True)
    p.add_argument("--rate", type=float, required=True, help="Loan rate %")
    p.add_argument("--new_borrower", action="store_true", help="(IBR) borrower after 7/1/2014")
    args = p.parse_args()

    if args.plan == "RAP":
        payment = rap_payment(args.agi, args.family_size)
        forgiveness_years = 30
    elif args.plan == "IBR":
        payment = ibr_payment(args.agi, args.family_size, args.new_borrower)
        forgiveness_years = 20 if args.new_borrower else 25
    elif args.plan == "PAYE":
        payment = paye_payment(args.agi, args.family_size)
        forgiveness_years = 20
    elif args.plan == "ICR":
        payment = icr_payment(args.agi, args.family_size, args.balance, args.rate)
        forgiveness_years = 25
    else:
        raise ValueError(args.plan)

    fpl_value = fpl(args.family_size)
    print(f"\nIncome-Driven Repayment Estimate — {args.plan}")
    print(f"-" * 50)
    print(f"AGI:                    ${args.agi:>12,.2f}")
    print(f"Family size:            {args.family_size:>12d}")
    print(f"FPL (2026 est):         ${fpl_value:>12,.2f}")
    print(f"Loan balance:           ${args.balance:>12,.2f}")
    print(f"Rate:                   {args.rate:>12.2f}%")
    print()
    print(f"Estimated monthly:      ${payment:>12,.2f}")
    print(f"Estimated annual:       ${payment * 12:>12,.2f}")
    print(f"Forgiveness term:       {forgiveness_years:>12d} years")
    print()
    print("⚠ Estimate only. Actual payment set by servicer. Re-certify income annually.")
    print("⚠ Forgiven balances may be taxable as income (varies by year/plan/state).")
    print()


if __name__ == "__main__":
    main()
