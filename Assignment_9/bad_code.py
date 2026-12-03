def calculate_bill(price, discount_percent):
    discounted_price = price - (price * discount_percent / 100)
    gst_amount = discounted_price * 0.18
    final_total = discounted_price + gst_amount
    print("Final Order Amount:")
    return round(final_total, 2)


if __name__ == "__main__":
    result = calculate_bill(1000, 10)
    print(result)
