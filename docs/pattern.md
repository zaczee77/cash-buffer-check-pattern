# Pattern note: check the buffer before spending it

## Why checking happens before payment

Cash is spent as payments run, and a buffer crossed in one plan cannot be uncrossed inside that same plan. Checking identifier, category, amount, and fit ahead of payment puts the decision where it costs nothing, and leaves the payment step for outflows that have already been cleared.

## Why planned order is kept

The check considers accepted outflows in the order they were planned. An outflow that would pass the buffer is deferred rather than dropped, and a smaller later outflow that still keeps the buffer can be cleared in the same plan. Deferral preserves the outflow for a later plan instead of forcing a choice between clearing everything and clearing nothing past the first large outflow.

## Why each unit of cash is counted once

A buffer check only means something when clearing updates the running balance at once. The demo keeps one running balance and admits an outflow only when its full amount keeps that balance at or above the buffer. An outflow that would pass the buffer stays deferred whole, so the plan never reports a clearing the buffer cannot absorb.

## Why a rejected outflow is never cleared

An outflow with no identifier cannot be tracked, and an outflow with a repeated identifier would be counted twice. An outflow with no amount, or an amount that is not positive, cannot be judged against any balance. An outflow with a category nobody defined cannot be placed in the known set. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing payment.

## Why the check pays nothing

Checking is a separate step from payment. Paying has its own constraints and its own confirmation. Keeping the payments made count at zero makes that boundary explicit and keeps a planning demo from standing in for a payment flow it does not model.

## What the demo models

1. An outflow list with identifiers, categories, and amounts.
2. A single starting cash figure and a single minimum buffer for one plan.
3. A known category list held in one place.
4. Intake checks for identifier presence, duplicates, amount presence, positive amount, and known category.
5. Planned order consideration of accepted outflows.
6. Clearing while the running balance stays at or above the buffer.
7. A deferred list for outflows that fit a later plan.
8. A count of payments made, which stays at zero.

## What the demo does not model

1. Real balances. The demo uses invented amounts in memory only.
2. Income or inflows. The demo models one plan of outflows only.
3. A payment flow. The demo pays nothing and schedules nothing.
4. Financial advice. The demo encodes no recommendation for any team.

## Grounding

The pattern connects to Spoke, a fintech cash planning project by Nirmeet Rao for founders and small teams, covering a runway forecast, what if scenarios, and bills matched with short term instruments that mature before payment. No metrics, users, or outcomes are claimed for Spoke. The demo is framed as a reference demo only, and the outflows, categories, and amounts in the demo are invented for illustration.
