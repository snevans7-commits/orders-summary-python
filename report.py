from datetime import datetime


def get_orders_summary(*, data, from_, to, group_by, min_amount=None):
    """
    Generate a summary of orders grouped by day or customer.

    Args:
        data: list of orders
        from_: start date string in YYYY-MM-DD format, inclusive
        to: end date string in YYYY-MM-DD format, inclusive
        group_by: either "day" or "customer"
        min_amount: optional minimum computed order amount

    Returns:
        {
            "results": [
                {
                    "key": str,
                    "count": int,
                    "totalAmount": number,
                    "avgAmount": number
                }
            ]
        }
    """

    start_date = datetime.strptime(from_, "%Y-%m-%d").date()
    end_date = datetime.strptime(to, "%Y-%m-%d").date()

    groups = {}

    for order in data:
        order_date = datetime.strptime(order["orderDate"], "%Y-%m-%d").date()

        if order_date < start_date or order_date > end_date:
            continue

        order_amount = 0
        for item in order.get("lineItems", []):
            order_amount += item["quantity"] * item["unitPrice"]

        if min_amount is not None and order_amount < min_amount:
            continue

        if group_by == "day":
            key = order["orderDate"]
        elif group_by == "customer":
            key = order["customerId"]
        else:
            raise ValueError('group_by must be either "day" or "customer"')

        if key not in groups:
            groups[key] = {
                "key": key,
                "count": 0,
                "totalAmount": 0,
            }

        groups[key]["count"] += 1
        groups[key]["totalAmount"] += order_amount

    results = []

    for group in groups.values():
        count = group["count"]
        total_amount = group["totalAmount"]

        results.append({
            "key": group["key"],
            "count": count,
            "totalAmount": total_amount,
            "avgAmount": total_amount / count,
        })

    results.sort(key=lambda group: group["key"])

    return {"results": results}
