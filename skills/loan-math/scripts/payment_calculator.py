#!/usr/bin/env python3
"""
payment_calculator.py — Compute fixed monthly payment and total cost for a
standard amortized loan, with optional origination fee adjustment.

Usage:
    python payment_calculator.py --principal 27000 --rate 6.39 --years 10
    python payment_calculator.py --principal 20000 --rate 8.94 --years 10 --fee 4.228
"""

import argparse


def monthly_payment(principal: float, annual_rate_pct: float, years: int) -> float:
    """Return the fixed monthly payment for an amortized loan."""
    if annual_rate_pct == 0:
        return principal / (years * 12)
    r = annual_rate_pct / 100 / 12
    n = years * 12
    return principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)


def effective_apr_with_fee(stated_rate_pct: float, fee_pct: float, years: int) -> float:
    """Closed-form approximation of effective APR including upfront origination fee."""
    if fee_pct == 0:
        return stated_rate_pct
    return stated_rate_pct + (fee_pct * 2 / years)


def main() -> None:
    p = argparse.ArgumentParser(description="College loan payment calculator")
    p.add_argument("--principal", type=float, required=True, help="Loan principal in dollars")
    p.add_argument("--rate", type=float, required=True, help="Annual interest rate %")
    p.add_argument("--years", type=int, required=True, help="Repayment term in years")
    p.add_argument("--fee", type=float, default=0.0, help="Origination fee % (deducted from disbursement)")
    args = p.parse_args()

    payment = monthly_payment(args.principal, args.rate, args.years)
    total_paid = payment * args.years * 12
    total_interest = total_paid - args.principal
    disbursed = args.principal * (1 - args.fee / 100)
    eff_apr = effective_apr_with_fee(args.rate, args.fee, args.years)

    print(f"\nLoan Summary")
    print(f"-" * 40)
    print(f"Principal (face value): ${args.principal:>12,.2f}")
    if args.fee > 0:
        print(f"Origination fee:        {args.fee:>12.3f}%")
        print(f"Disbursed to school:    ${disbursed:>12,.2f}")
    print(f"Annual rate:            {args.rate:>12.2f}%")
    print(f"Term:                   {args.years:>12d} years")
    print()
    print(f"Monthly payment:        ${payment:>12,.2f}")
    print(f"Total paid:             ${total_paid:>12,.2f}")
    print(f"Total interest:         ${total_interest:>12,.2f}")
    print(f"Interest as % of loan:  {(total_interest / args.principal) * 100:>12.1f}%")
    if args.fee > 0:
        print(f"Effective APR (est):    {eff_apr:>12.2f}%")
    print()


if __name__ == "__main__":
    main()
