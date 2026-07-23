#!/usr/bin/env python3
"""
Income-Based Household Expense Splitter

Splits shared expenses proportionally based on annual income.

Defaults:
    You:     $125,000
    Partner: $62,000
"""

from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

CENT = Decimal("0.01")


def money(x: Decimal) -> Decimal:
    """Round to the nearest cent."""
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def prompt_decimal(label: str, default: Decimal | None = None, blank_zero: bool = False) -> Decimal:
    """
    Prompt for a decimal value.

    - If default is provided, pressing Enter returns the default.
    - If blank_zero=True, pressing Enter returns 0.00.
    """
    while True:
        if default is not None:
            prompt = f"{label} [{default}]: "
        else:
            prompt = f"{label}: "

        raw = input(prompt).strip().replace("$", "").replace(",", "")

        if raw == "":
            if blank_zero:
                return Decimal("0")
            if default is not None:
                return default

        try:
            value = Decimal(raw)
            if value < 0:
                raise ValueError
            return value
        except (InvalidOperation, ValueError):
            print("Please enter a valid non-negative number.")


def split_bill(total: Decimal, your_income: Decimal, partner_income: Decimal):
    """Split a bill according to income."""
    total_income = your_income + partner_income

    your_share = money(total * your_income / total_income)
    partner_share = money(total - your_share)

    return your_share, partner_share


def main():
    print("\nIncome-Based Rent Splitter")
    print("-" * 40)

    # Income defaults stay the same every month.
    your_income = prompt_decimal("Your annual income", Decimal("125000"))
    partner_income = prompt_decimal("Partner annual income", Decimal("62000"))

    total_income = your_income + partner_income

    print("\nIncome Ratio")
    print(f"  You:     {your_income / total_income * 100:.2f}%")
    print(f"  Partner: {partner_income / total_income * 100:.2f}%")

    print("\nEnter monthly bills (press Enter for $0.00)\n")

    # Bills NEVER have remembered defaults.
    rent = prompt_decimal("Rent", blank_zero=True)
    electricity = prompt_decimal("Electricity", blank_zero=True)
    other = prompt_decimal("Other Shared Bills", blank_zero=True)

    expenses = [
        ("Rent", rent),
        ("Electricity", electricity),
        ("Other", other),
    ]

    print("\nBreakdown")
    print("-" * 64)
    print(f"{'Expense':<18}{'Total':>14}{'You':>14}{'Partner':>14}")
    print("-" * 64)

    your_total = Decimal("0")
    partner_total = Decimal("0")
    grand_total = Decimal("0")

    for name, total in expenses:
        your, partner = split_bill(total, your_income, partner_income)

        print(
            f"{name:<18}"
            f"${money(total):>13,.2f}"
            f"${your:>13,.2f}"
            f"${partner:>13,.2f}"
        )

        your_total += your
        partner_total += partner
        grand_total += money(total)

    print("-" * 64)
    print(
        f"{'TOTAL':<18}"
        f"${grand_total:>13,.2f}"
        f"${your_total:>13,.2f}"
        f"${partner_total:>13,.2f}"
    )

    print(f"\nCheck: ${your_total:,.2f} + ${partner_total:,.2f} = ${grand_total:,.2f}")


if __name__ == "__main__":
    main()
