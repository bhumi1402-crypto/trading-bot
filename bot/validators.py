def validate_inputs(symbol, side, order_type, quantity, price=None):
    errors = []

    # Check symbol
    if not symbol or not symbol.isalpha():
        errors.append("Symbol must contain only letters (e.g. BTCUSDT)")

    # Check side
    if side not in ["BUY", "SELL"]:
        errors.append("Side must be BUY or SELL")

    # Check order type
    if order_type not in ["MARKET", "LIMIT"]:
        errors.append("Order type must be MARKET or LIMIT")

    # Check quantity
    try:
        qty = float(quantity)
        if qty <= 0:
            errors.append("Quantity must be greater than 0")
    except (ValueError, TypeError):
        errors.append("Quantity must be a valid number (e.g. 0.01)")

    # Check price for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders")
        else:
            try:
                p = float(price)
                if p <= 0:
                    errors.append("Price must be greater than 0")
            except (ValueError, TypeError):
                errors.append("Price must be a valid number (e.g. 30000)")

    return errors