from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(symbol, side, order_type, quantity, price=None):
    client = BinanceClient()

    # Print order summary before sending
    print("\n" + "="*50)
    print("         ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"  Symbol     : {symbol.upper()}")
    print(f"  Side       : {side.upper()}")
    print(f"  Order Type : {order_type.upper()}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("="*50 + "\n")

    logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")

    # Place the order
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    # Print response details
    print("\n" + "="*50)
    print("         ORDER RESPONSE")
    print("="*50)

    if "orderId" in response:
        print(f"  Order ID     : {response.get('orderId')}")
        print(f"  Status       : {response.get('status')}")
        print(f"  Executed Qty : {response.get('executedQty')}")
        print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")
        print("="*50)
        print("\n✅ ORDER PLACED SUCCESSFULLY!\n")
        logger.info("Order placed successfully!")
    else:
        print(f"  Error Code : {response.get('code')}")
        print(f"  Message    : {response.get('msg')}")
        print("="*50)
        print("\n❌ ORDER FAILED!\n")
        logger.error(f"Order failed: {response}")

    return response