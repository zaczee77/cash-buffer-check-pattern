# Demo: cash buffer check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every outflow, category, and amount in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 buffer_demo.py

## What it does

1. It receives 10 invented outflows, each with an identifier, a category, and an amount, against starting cash of 10000 and a buffer of 2000.
2. Intake rejects a duplicate item, a missing identifier, a missing amount, and an unknown category, which leaves 6 accepted outflows.
3. It considers accepted outflows in planned order against the running balance.
4. It clears item 1, item 2, item 3, item 4, and item 6, with a remaining balance of 2200.
5. It reports item 5 as deferred for a later plan. It makes no payment, and the payments made count stays at zero.

## Expected result

Six outflows are accepted and four are rejected, one for each named reason. Five outflows are cleared and one outflow is deferred. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Spoke product and not financial advice. It reads no live balance, contacts no bank, and pays nothing on any system.
