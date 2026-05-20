import argparse
from bot.validators import validate_inputs
from bot.orders import place_order
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="🤖 Binance Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol (e.g. BTCUSDT)"
    )
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "--type",
        required=True,
        dest="order_type",
        choices=["MARKET", "LIMIT"],
        help="Order type: MARKET or LIMIT"
    )
    parser.add_argument(
        "--quantity",
        required=True,
        help="Quantity to buy or sell (e.g. 0.01)"
    )
    parser.add_argument(
        "--price",
        required=False,
        help="Price for LIMIT orders (e.g. 30000)"
    )

    args = parser.parse_args()

    # Validate inputs
    errors = validate_inputs(
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price
    )

    if errors:
        print("\n❌ Invalid inputs:")
        for error in errors:
            print(f"  - {error}")
        print()
        logger.error(f"Validation failed: {errors}")
        return

    # Place the order
    place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price
    )

if __name__ == "__main__":
    main()