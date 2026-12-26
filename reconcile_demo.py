"""Minimal row-by-row reconciliation check (ITRAZBOR teaching example)."""
from collections import Counter

STORE_EXPORT = [
    ("K-410", 900, "sale"),
    ("K-411", 1200, "sale"),
    ("K-412", 1200, "cancel"),
    ("K-413", 2600, "sale"),
]

CENTRAL_LEDGER = [
    ("K-410", 900, "sale"),
    ("K-411", 1200, "cancel"),
    ("K-412", 1200, "sale"),
    ("K-413", 2600, "sale"),
]


def net_sales(rows):
    return sum(amount for _, amount, status in rows if status == "sale")


def reconcile(left, right):
    left_c = Counter(left)
    right_c = Counter(right)
    only_left = sorted((left_c - right_c).elements())
    only_right = sorted((right_c - left_c).elements())
    return {
        "store_total": net_sales(left),
        "ledger_total": net_sales(right),
        "row_count_match": len(left) == len(right),
        "only_in_store": only_left,
        "only_in_ledger": only_right,
        "ok": not only_left and not only_right,
    }


if __name__ == "__main__":
    result = reconcile(STORE_EXPORT, CENTRAL_LEDGER)
    print(f"Store total: {result['store_total']} | Ledger total: {result['ledger_total']}")
    print(f"Row count match: {result['row_count_match']}")
    print(f"Exact match: {result['ok']}")
    print("Only in store:", result["only_in_store"])
    print("Only in ledger:", result["only_in_ledger"])
