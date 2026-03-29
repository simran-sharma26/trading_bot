from client import client
import logging

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order Success: {order}")
        return order

    except Exception as e:
        logging.error(f"Order Failed: {str(e)}")
        return {"error": str(e)}