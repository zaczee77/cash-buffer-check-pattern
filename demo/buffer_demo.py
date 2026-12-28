"""Cash buffer check reference demo.

Plain Python, no external packages, no network calls.
Every outflow, category, and amount below is invented for illustration.
This checks a plan only and makes no payment.
"""


KNOWN_CATEGORIES = ["payroll", "rent", "software", "tax"]

STARTING_CASH = 10000
BUFFER = 2000

SAMPLE_OUTFLOWS = [
    {"id": "item 1", "category": "payroll", "amount": 3000},
    {"id": "item 2", "category": "rent", "amount": 2000},
    {"id": "item 3", "category": "software", "amount": 500},
    {"id": "item 4", "category": "tax", "amount": 1500},
    {"id": "item 5", "category": "payroll", "amount": 2500},
    {"id": "item 6", "category": "software", "amount": 800},
    {"id": "item 6", "category": "software", "amount": 800},
    {"id": "", "category": "rent", "amount": 1000},
    {"id": "item 9", "category": "tax", "amount": None},
    {"id": "item 10", "category": "marketing", "amount": 400},
]


def check(outflows, starting_cash, buffer):
    accepted = []
    rejections = []
    seen_ids = set()

    for outflow in outflows:
        outflow_id = outflow.get("id", "")
        if not outflow_id:
            rejections.append("missing identifier")
            continue
        if outflow_id in seen_ids:
            rejections.append("duplicate item")
            continue
        amount = outflow.get("amount")
        if amount is None:
            rejections.append("missing amount")
            continue
        if amount <= 0:
            rejections.append("invalid amount")
            continue
        category = outflow.get("category", "")
        if category not in KNOWN_CATEGORIES:
            rejections.append("unknown category")
            continue
        seen_ids.add(outflow_id)
        accepted.append(outflow)

    cleared = []
    deferred = []
    balance = starting_cash

    for outflow in accepted:
        if balance - outflow["amount"] >= buffer:
            cleared.append(outflow["id"])
            balance -= outflow["amount"]
        else:
            deferred.append(outflow["id"])

    return {
        "received": len(outflows),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "cleared": cleared,
        "deferred": sorted(deferred),
        "balance": balance,
        "buffer": buffer,
        "payments_made": 0,
    }


def main():
    result = check(SAMPLE_OUTFLOWS, STARTING_CASH, BUFFER)

    print("Cash buffer check reference demo")
    print("All sample outflows, categories, and amounts are invented.")
    print(f"Outflows received: {result['received']}")
    print(f"Outflows accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Cleared for this plan: {', '.join(result['cleared'])}")
    print(f"Deferred to a later plan: {', '.join(result['deferred'])}")
    print(f"Remaining balance: {result['balance']}")
    print(f"Buffer kept: {result['buffer']}")
    print(f"Payments made: {result['payments_made']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing amount",
        "missing identifier",
        "unknown category",
    ]
    assert result["cleared"] == ["item 1", "item 2", "item 3", "item 4", "item 6"]
    assert result["deferred"] == ["item 5"]
    assert result["balance"] == 2200
    assert result["buffer"] == 2000
    assert result["payments_made"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
