#!/usr/bin/env python3
"""
amortization.py — Generate a month-by-month amortization schedule.

Usage:
    python amortization.py --principal 27000 --rate 6.39 --years 10
    python amortization.py --principal 27000 --rate 6.39 --years 10 --output schedule.csv
    python amortization.py --principal 27000 --rate 6.39 --years 10 --extra_payment 100
"""

import argparse
import csv
import sys


def amortization_schedule(principal: float, annual_rate_pct: float, years: int, extra_payment: float = 0.0):
    """Yield (month, payment, principal_paid, interest_paid, balance) tuples."""
    r = annual_rate_pct / 100 / 12
    n = years * 12
    if r == 0:
        base_payment = principal / n
    else:
        base_payment = principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)

    balance = principal
    month = 0
    while balance > 0.005 and month < n * 2:  # safety bound
        month += 1
        interest = balance * r
        payment_this_month = base_payment + extra_payment
        principal_paid = payment_this_month - interest
        if principal_paid > balance:
            principal_paid = balance
            payment_this_month = principal_paid + interest
        balance -= principal_paid
        yield month, payment_this_month, principal_paid, interest, balance


def main() -> None:
    p = argparse.ArgumentParser(description="Loan amortization schedule generator")
    p.add_argument("--principal", type=float, required=True)
    p.add_argument("--rate", type=float, required=True, help="Annual rate %")
    p.add_argument("--years", type=int, required=True)
    p.add_argument("--extra_payment", type=float, default=0.0, help="Extra dollars per month")
    p.add_argument("--output", type=str, default=None, help="CSV file path (optional)")
    p.add_argument("--summary_only", action="store_true", help="Skip per-month detail")
    args = p.parse_args()

    rows = list(amortization_schedule(args.principal, args.rate, args.years, args.extra_payment))

    total_paid = sum(row[1] for row in rows)
    total_interest = sum(row[3] for row in rows)
    actual_months = len(rows)

    if args.output:
        with open(args.output, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["month", "payment", "principal", "interest", "balance"])
            for row in rows:
                w.writerow([row[0], f"{row[1]:.2f}", f"{row[2]:.2f}", f"{row[3]:.2f}", f"{row[4]:.2f}"])
        print(f"Amortization schedule written to {args.output}")
    elif not args.summary_only:
        print(f"{'Month':>6} {'Payment':>10} {'Principal':>10} {'Interest':>10} {'Balance':>12}")
        print("-" * 52)
        for row in rows:
            print(f"{row[0]:>6} ${row[1]:>9,.2f} ${row[2]:>9,.2f} ${row[3]:>9,.2f} ${row[4]:>11,.2f}")

    print()
    print(f"Total paid:      ${total_paid:>12,.2f}")
    print(f"Total interest:  ${total_interest:>12,.2f}")
    print(f"Months to payoff:{actual_months:>12d}  ({actual_months / 12:.1f} years)")
    if args.extra_payment > 0:
        baseline_total = args.principal + (rows[0][1] - args.extra_payment) * args.years * 12 - args.principal
        print(f"Extra payment:   ${args.extra_payment:>12,.2f}/month")
        print(f"Months saved:    {(args.years * 12 - actual_months):>12d}")


if __name__ == "__main__":
    main()
