import logging

from bot.client import BinanceClient


class OrderManager:
    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):

        logging.info(
            f"Placing MARKET order: {symbol} {side} {quantity}"
        )

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        logging.info(
            f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}"
        )

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        return response