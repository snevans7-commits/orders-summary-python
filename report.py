def get_orders_summary(data, from_, to, group_by, min_amount=None):
    # Filter orders by date range
    filtered = [
        order for order in data
        if from_ <= order["orderDate"] <= to
    ]

    # Compute order amounts and optionally filter by min_amount
    processed = []
    for order in filtered:
        amount = sum(
            item["quantity"] * item["unitPrice"]
            for item in order["items"]
        )
        if min_amount is not None and amount < min_amount:
            continue
        processed.append((order, amount))

    # Group by day or customer
    groups = {}
    for order, amount in processed:
        if group_by == "day":
            key = order["orderDate"]
        elif group_by == "customer":
            key = order["customerId"]
        else:
            raise ValueError("group_by must be 'day' or 'customer'")

        if key not in groups:
            groups[key] = []
        groups[key].append(amount)

    # Build summary results
    results = []
    for key, amounts in groups.items():
        total = sum(amounts)
        count = len(amounts)
        avg = total / count
        results.append({
            "key": key,
            "count": count,
            "totalAmount": total,
            "avgAmount": avg
        })

    # Sort by key ascending
    results.sort(key=lambda x: x["key"])
    return results
