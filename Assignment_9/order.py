"""Order processing module for discount, GST, and final order total calculations.

Assumptions:
- Default GST rate is 18%.
- Discount is applied before calculating GST.
"""

DEFAULT_GST_RATE = 18


def calculate_discount(price, discount_percent):
    """Return the discount amount for a given price and discount percentage."""
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount percentage must be between 0 and 100.")

    discount_amount = price * (discount_percent / 100)
    return round(discount_amount, 2)


def calculate_gst(amount, gst_rate=DEFAULT_GST_RATE):
    """Return the GST amount for a given taxable amount."""
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    if gst_rate < 0:
        raise ValueError("GST rate cannot be negative.")

    gst_amount = amount * (gst_rate / 100)
    return round(gst_amount, 2)


def calculate_order_total(price, discount_percent=0, gst_rate=DEFAULT_GST_RATE):
    """Return the final payable order total after applying discount and GST."""
    discount = calculate_discount(price, discount_percent)
    discounted_price = price - discount
    gst = calculate_gst(discounted_price, gst_rate)
    return round(discounted_price + gst, 2)


if __name__ == "__main__":
    sample_price = 1000
    sample_discount = 10

    discount_amt = calculate_discount(sample_price, sample_discount)
    discounted_amt = sample_price - discount_amt
    gst_amt = calculate_gst(discounted_amt)
    final_total = calculate_order_total(sample_price, sample_discount)

    print(f"Original Price: {sample_price}")
    print(f"Discount ({sample_discount}%): {discount_amt}")
    print(f"Price After Discount: {discounted_amt}")
    print(f"GST ({DEFAULT_GST_RATE}%): {gst_amt}")
    print(f"Final Order Total: {final_total}")
