def parse_orders(lines):
    """Turn comma-separated order lines into dictionaries."""
    orders = []
    for line in lines:
        values = line.split(",")
        if len(values) != 4:
            raise ValueError("An order line must contain id,item,qty,price")
        order_id, item, qty, price = values
        orders.append({
            "id": int(order_id.strip()),
            "item": item.strip(),
            "qty": int(qty.strip()),
            "price": float(price.strip()),
        })
    return orders


def order_total(order):
    """Return quantity multiplied by price, rounded to two decimals."""
    return round(order["qty"] * order["price"], 2)
