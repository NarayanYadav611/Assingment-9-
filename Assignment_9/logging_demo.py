"""Order processing logging demonstration using Python's logging module."""

import logging

from order import calculate_discount, calculate_gst, calculate_order_total

logging.basicConfig(
    filename="application.log",
    filemode="w",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def process_order(order_id, price, discount_percent):
    """Process an order and log events at DEBUG, INFO, WARNING, and ERROR levels."""
    logging.info(
        "Starting order %s (price=%.2f, discount=%s%%).",
        order_id,
        price,
        discount_percent,
    )

    if discount_percent > 50:
        logging.warning(
            "Order %s has a high discount (%s%%). Manager review recommended.",
            order_id,
            discount_percent,
        )

    try:
        discount = calculate_discount(price, discount_percent)
        discounted_price = price - discount
        gst = calculate_gst(discounted_price)
        total = calculate_order_total(price, discount_percent)

        logging.debug(
            "Order %s details: discount=%.2f, discounted_price=%.2f, gst=%.2f.",
            order_id,
            discount,
            discounted_price,
            gst,
        )
        logging.info("Order %s completed successfully. Final total: %.2f.", order_id, total)
        return total
    except ValueError as exc:
        logging.error("Order %s failed due to invalid input: %s", order_id, exc)
        return None


if __name__ == "__main__":
    process_order("ORD-101", 1000, 10)
    process_order("ORD-102", 2000, 60)
    process_order("ORD-103", -500, 10)
    print("Order processing finished. Check application.log for details.")
