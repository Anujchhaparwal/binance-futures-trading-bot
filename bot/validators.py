def validate_order(symbol, side, order_type, quantity, price=None):

    if not symbol:
        raise ValueError("Symbol cannot be empty")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Limit orders require a valid price")