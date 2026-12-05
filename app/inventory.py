def add_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("Quantity cannot be negative")
    updated = dict(stock)
    updated[item] = updated.get(item, 0) + qty
    return updated


def remove_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("Quantity cannot be negative")
    held = stock.get(item, 0)
    if qty > held:
        raise ValueError("Requested quantity exceeds stock held")
    updated = dict(stock)
    updated[item] = held - qty
    return updated


def low_stock(stock, threshold):
    return [item for item, qty in stock.items() if qty < threshold]
