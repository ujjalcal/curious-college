#!/usr/bin/env python3
"""
compare_loans.py — Side-by-side comparison of two or more loan offers,
including origination fees and total cost over the life of the loan.

Usage:
    python compare_loans.py --loan "PLUS:20000:8.94:4.228:10" --loan "Private:20000:7.25:0:10"
    python compare_loans.py --loan "Sub:5500:6.39:1.057:10" --loan "Unsub:6500:6.39:1.057:10"

Format for --loan: Name:Principal:Rate%:OriginationFee%:Years
"""

import argparse


def monthly_payment(principal: float, annual_rate_pct: float, years: int) -> float:
    if annual_rate_pct == 0:
        return principal / (years * 12)
    r = annual_rate_pct / 100 / 12
    n = years * 12
    return principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)


def parse_loan(spec: str):
    parts = spec.split(":")
    if len(parts) != 5:
        raise ValueError(f"Bad loan spec: {spec}. Use Name:Principal:Rate:Fee:Years")
    name, principal, rate, fee, years = parts
    return {
        "name": name,
        "principal": float(principal),
        "rate": float(rate),
        "fee": float(fee),
        "years": int(years),
    }


def analyze(loan):
    payment = monthly_payment(loan["principal"], loan["rate"], loan["years"])
    total_paid = payment * loan["years"] * 12
    total_interest = total_paid - loan["principal"]
    disbursed = loan["principal"] * (1 - loan["fee"] / 100)
    fee_dollars = loan["principal"] - disbursed
    # all-in cost = total paid + fee opportunity (the fee dollars don't reach school)
    all_in_cost = total_paid  # what borrower pays
    cost_to_school_ratio = total_paid / disbursed if disbursed > 0 else 0
    return {
        **loan,
        "monthly_payment": payment,
        "total_paid": total_paid,
        "total_interest": total_interest,
        "disbursed": disbursed,
        "fee_dollars": fee_dollars,
        "all_in_cost": all_in_cost,
        "cost_per_dollar_received": cost_to_school_ratio,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Compare loan offers")
    p.add_argument("--loan", action="append", required=True,
                   help="Format: Name:Principal:Rate%:Fee%:Years")
    args = p.parse_args()

    loans = [analyze(parse_loan(spec)) for spec in args.loan]

    # Header
    name_w = max(8, max(len(l["name"]) for l in loans))
    print(f"\nLoan Comparison")
    print(f"-" * (name_w + 75))
    print(f"{'Loan':<{name_w}} {'Principal':>11} {'Rate':>7} {'Fee':>7} "
          f"{'Yrs':>4} {'Monthly':>10} {'TotalPaid':>11} {'Interest':>10} {'$/$Recv':>8}")
    print(f"-" * (name_w + 75))
    for l in loans:
        print(f"{l['name']:<{name_w}} "
              f"${l['principal']:>10,.0f} "
              f"{l['rate']:>6.2f}% "
              f"{l['fee']:>6.2f}% "
              f"{l['years']:>4d} "
              f"${l['monthly_payment']:>9,.2f} "
              f"${l['total_paid']:>10,.0f} "
              f"${l['total_interest']:>9,.0f} "
              f"{l['cost_per_dollar_received']:>7.2f}x")
    print()
    if len(loans) >= 2:
        cheapest = min(loans, key=lambda l: l["all_in_cost"])
        most_expensive = max(loans, key=lambda l: l["all_in_cost"])
        delta = most_expensive["all_in_cost"] - cheapest["all_in_cost"]
        print(f"Cheapest:  {cheapest['name']:<{name_w}} (${cheapest['all_in_cost']:,.0f} total)")
        print(f"Most expensive: {most_expensive['name']:<{name_w}} (${most_expensive['all_in_cost']:,.0f} total)")
        print(f"Delta:     ${delta:,.0f} over life of loan")
        print()
        print("Note: $/$Recv = total paid per dollar actually disbursed to school.")
        print("       Higher = more expensive once origination fee is accounted for.")
    print()


if __name__ == "__main__":
    main()
