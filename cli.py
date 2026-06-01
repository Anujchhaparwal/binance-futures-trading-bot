from bot.logging_config import setup_logger
from bot.validators import validate_order
from bot.orders import OrderManager


setup_logger()


def main():

    try:

        symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()

        side = input(
            "Enter Side (BUY/SELL): "
        ).upper()

        order_type = input(
            "Enter Order Type (MARKET/LIMIT): "
        ).upper()

        quantity = float(
            input("Enter Quantity: ")
        )

        price = None

        if order_type == "LIMIT":
            price = float(
                input("Enter Price: ")
            )

        validate_order(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        manager = OrderManager()

        if order_type == "MARKET":

            response = manager.place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            response = manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\nORDER SUCCESSFUL\n")

        print(f"Order ID: {response.get('orderId')}")
        print(f"Symbol: {response.get('symbol')}")
        print(f"Side: {response.get('side')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
    except Exception as e:

        print(f"\nERROR: {e}")


if __name__ == "__main__":
    main()