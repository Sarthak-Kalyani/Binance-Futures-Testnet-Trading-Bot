import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    if args.type == "LIMIT" and args.price is None:
        print("Price required for LIMIT order")
        return

    client = get_client()

    print("Placing Order...")
    print(vars(args))

    order = place_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    if order:
        print("\n✅ Order Successful")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Qty: {order['executedQty']}")

        if order['status'] == "NEW":
            print("ℹ️ Order placed successfully but not executed yet (Testnet behavior)")
    else:
        print("\n❌ Order Failed")


if __name__ == "__main__":
    main()