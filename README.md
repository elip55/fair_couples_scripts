# Fair Splitter

A little program that splits your shared monthly bills (rent, electricity,
etc.) fairly — not 50/50, but based on how much each of you earns.

If one of you makes more money, this program says that person should pay a
bigger share of the bills, in proportion to income. For example, if you earn
twice as much as your partner, you'll pay twice as much toward rent.

## Why not just split everything in half?

A flat 50/50 split can be a bigger burden on the lower earner. This program
does the math so that both people are paying the *same percentage of their
income* toward shared expenses, instead of the same dollar amount.

## How to run it

1. Open a terminal (on a Mac, search for "Terminal" in Spotlight).
2. Navigate to this folder. For example:
   ```
   cd Documents/code/fair_couples_scripts
   ```
3. Run the program:
   ```
   python3 split.py
   ```
4. Answer the questions it asks you (see below).

## What it will ask you

The program asks a few questions one at a time, and you type an answer and
press Enter.

1. **Your annual income** — how much you make per year, before taxes.
   There's a default value in brackets, e.g. `[125000]`. If that number is
   still correct, just press Enter without typing anything.
2. **Partner annual income** — same idea, but for your partner.
3. **Rent, Electricity, Other Shared Bills** — how much each of these costs
   *this month*. Unlike income, these never have a saved default — you type
   a fresh number every time, or press Enter to enter $0.00 (if there's no
   bill for that category this month).

You can type numbers with or without a dollar sign or commas — `$3,200`,
`3200`, and `3200.00` all work the same.

## What it shows you

First, your **income ratio** — what percent of your combined income each of
you earns. This is the percentage that gets applied to every bill.

Then, a table breaking down each bill:

```
Expense              Total           You       Partner
----------------------------------------------------------------
Rent              $3,200.00     $2,150.34     $1,049.66
Electricity         $180.00       $120.97        $59.03
Other                $50.00        $33.60        $16.40
----------------------------------------------------------------
TOTAL             $3,430.00     $2,304.91     $1,125.09
```

- **Total** — the full bill amount.
- **You / Partner** — each person's share of that bill, based on the income
  ratio above.

At the very end there's a "Check" line that adds your share and your
partner's share back together, so you can confirm it matches the total —
just a sanity check that the math worked out.

## A note on rounding

Money can't be split into fractions of a cent, so the program always rounds
to the nearest cent. To make sure nothing gets lost or double-counted in
rounding, it calculates your share first, then gives your partner *whatever
is left over* (total minus your share) rather than rounding both
independently. That's why the numbers always add up exactly to the total.

## For the curious: what's actually in the file

If you ever open `split.py`, here's what each part does, in plain terms:

- **`money(...)`** — takes a dollar amount and rounds it to the nearest
  cent (so you never see something like $12.4567).

- **`prompt_decimal(...)`** — this is the part that asks you a question in
  the terminal and waits for you to type a number. It:
  - Shows a default value in brackets if there is one (income does; bills
    don't).
  - Lets you press Enter to accept that default, or to enter $0.00 for
    bills.
  - Cleans up whatever you type (removes `$` and `,`).
  - Keeps asking if you type something that isn't a valid number, or a
    negative number.

- **`split_bill(...)`** — takes one bill amount plus both incomes, and
  returns two numbers: your share and your partner's share. This is the
  actual "fair split" math: it multiplies the bill by your percentage of
  the combined income, rounds it, and gives your partner the remainder.

- **`main()`** — runs the whole program from top to bottom: asks for
  incomes, shows the income ratio, asks for each bill, calculates the
  split for each one using `split_bill`, and prints the final table.

- The very last two lines (`if __name__ == "__main__": main()`) are just a
  standard Python way of saying "when this file is run directly, start the
  program." You don't need to worry about this part.
