#!/usr/bin/env python3
"""
capitalization.py — Project in-school interest accrual and capitalization for
unsubsidized federal loans, comparing scenarios with and without in-school
interest payments.

Usage:
    python capitalization.py --disbursements "5500@1,6500@2,7500@3,7500@4" --rate 6.39
    python capitalization.py --disbursements "5500@1,6500@2,7500@3,7500@4" --rate 6.39 --grace_months 6 --in_school_payment 50
"""

import argparse


def parse_disbursements(spec: str):
    """Parse 'amount@year,amount@year' into list of (amount, year) tuples."""
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "@" not in part:
            raise ValueError(f"Bad disbursement: {part}")
        amt, yr = part.split("@")
        out.append((float(amt), int(yr)))
    return out


def project(disbursements, rate_pct, school_years, grace_months, in_school_payment):
    """
    Returns dict with end-of-school principal, accrued interest, and capitalized balance.
    Assumes each disbursement is at the start of the listed year and accrues until
    end of school + grace period. In-school payment applies monthly across all months
    after the first disbursement until repayment start.
    """
    daily_rate = rate_pct / 100 / 365
    total_months = school_years * 12 + grace_months
    monthly_accrued = 0.0
    principal = 0.0

    # Track accrual month by month
    balance_history = []
    for month in range(1, total_months + 1):
        # Add disbursements that hit this month (start of year)
        for amt, yr in disbursements:
            if month == (yr - 1) * 12 + 1:
                principal += amt
        # Accrue daily interest for ~30.42 days
        days = 30.4375
        accrued_this_month = principal * daily_rate * days
        monthly_accrued += accrued_this_month
        # Apply in-school payment
        if in_school_payment > 0:
            paid = min(in_school_payment, monthly_accrued)
            monthly_accrued -= paid

        balance_history.append((month, principal, monthly_accrued))

    final_principal = principal
    final_unpaid_interest = monthly_accrued
    capitalized_principal = final_principal + final_unpaid_interest

    return {
        "disbursed_total": final_principal,
        "accrued_interest": final_unpaid_interest,
        "capitalized_balance": capitalized_principal,
        "total_in_school_payments": in_school_payment * total_months if in_school_payment > 0 else 0.0,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="In-school capitalization projection")
    p.add_argument("--disbursements", type=str, required=True,
                   help='Format: "5500@1,6500@2,7500@3,7500@4" (amount@year)')
    p.add_argument("--rate", type=float, required=True, help="Annual rate %")
    p.add_argument("--grace_months", type=int, default=6)
    p.add_argument("--in_school_payment", type=float, default=0.0,
                   help="Monthly $ paid during school + grace toward interest")
    args = p.parse_args()

    disbursements = parse_disbursements(args.disbursements)
    school_years = max(yr for _, yr in disbursements)

    no_pay = project(disbursements, args.rate, school_years, args.grace_months, 0.0)
    with_pay = project(disbursements, args.rate, school_years, args.grace_months, args.in_school_payment)

    print(f"\nIn-School Capitalization Projection")
    print(f"-" * 50)
    print(f"Total disbursed:        ${no_pay['disbursed_total']:>12,.2f}")
    print(f"Annual rate:            {args.rate:>12.2f}%")
    print(f"School years:           {school_years:>12d}")
    print(f"Grace period:           {args.grace_months:>12d} months")
    print()
    print(f"Scenario A — No in-school payments:")
    print(f"  Accrued interest:     ${no_pay['accrued_interest']:>12,.2f}")
    print(f"  Capitalized balance:  ${no_pay['capitalized_balance']:>12,.2f}")
    print()
    if args.in_school_payment > 0:
        print(f"Scenario B — Pay ${args.in_school_payment}/month during school + grace:")
        print(f"  Total paid in school: ${with_pay['total_in_school_payments']:>12,.2f}")
        print(f"  Remaining accrued:    ${with_pay['accrued_interest']:>12,.2f}")
        print(f"  Capitalized balance:  ${with_pay['capitalized_balance']:>12,.2f}")
        savings = no_pay['capitalized_balance'] - with_pay['capitalized_balance']
        print()
        print(f"  Capitalization avoided: ${savings:>10,.2f}")
        # Approximate full repayment savings (10-year amortization on the balance)
        # Full interest savings extends beyond just capitalization
        print(f"  (Over 10-yr repayment, ~${savings * 1.4:,.0f} less paid total)")
    print()


if __name__ == "__main__":
    main()
