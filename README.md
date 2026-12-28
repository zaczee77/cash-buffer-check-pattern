# Cash buffer check pattern

A pattern note and a small runnable reference demo for checking which planned outflows can be cleared while keeping a minimum cash buffer in place. The pattern connects to Spoke, a fintech cash planning project by Nirmeet Rao for founders and small teams. Spoke covers a runway forecast, what if scenarios, and bills matched with short term instruments that mature before payment.

## The problem

A cash buffer can be spent only if a plan protects it on purpose. An outflow counted twice drains the plan twice on paper and can push a team below the buffer it meant to keep. An outflow with no amount recorded cannot be judged against any balance at all. An outflow that would drop the balance below the buffer cannot be cleared in that plan, even when cash on hand would cover it alone.

The fix is to check at intake, before any payment is made. An outflow needs an identifier, a known category, and a positive amount. Accepted outflows are considered in planned order. Each cleared outflow lowers the running balance at once. An outflow that would pass the buffer stays deferred for a later plan, and a smaller later outflow that still keeps the buffer can be cleared. The check itself pays nothing, so the plan stays a plan rather than an action.

## What the pattern requires

1. Every outflow carries an identifier, a category, and an amount.
2. Intake rejects an outflow with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects an outflow with no amount as a missing amount and an outflow whose amount is not positive as an invalid amount.
4. Intake rejects an outflow whose category is outside the known set as an unknown category.
5. The known category list is held in one place, so every outflow is judged against the same set.
6. Accepted outflows are considered in planned order.
7. An outflow is cleared only when the balance after it stays at or above the buffer.
8. The amount of a cleared outflow is subtracted at once, so no unit of cash is counted twice.
9. An outflow that would pass the buffer is reported as deferred, with no partial clearing.
10. No payment is made by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented outflows into the check against starting cash of 10000 and a buffer of 2000. Six outflows are accepted, four are rejected for four named reasons, five outflows are cleared, and one outflow stays deferred. It reports a remaining balance of 2200, and the payments made count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why checking happens before payment, why each unit of cash is counted once, and what the demo does and does not model.

## What this is not

This demo is not the Spoke product and it is not financial advice. It works on invented outflows in memory only, reads no file from disk, and contacts no bank or payment system. A real system would add the steps this demo does not model, such as live balances, payment approval, and an actual payment flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Spoke.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
