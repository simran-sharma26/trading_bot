from orders import place_order
from logger_config import setup_logger

def main():
    setup_logger()

    print("===== Binance Futures Trading Bot =====")

    try:
        symbol = input("Enter symbol (e.g. BTCUSDT): ").upper()
        side = input("BUY or SELL: ").upper()
        order_type = input("MARKET or LIMIT: ").upper()
        quantity = float(input("Enter quantity: "))

        price = None
        if order_type == "LIMIT":
            price = float(input("Enter price: "))

        print("\nPlacing order...\n")

        result = place_order(symbol, side, order_type, quantity, price)

        print("===== RESULT =====")
        print(result)

    except Exception as e:
        print("Error:", str(e))


if __name__ == "__main__":
    main()