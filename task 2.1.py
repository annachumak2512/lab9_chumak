def calculate_discount(price, discount_percent, is_member=False):
    price_after_first_discount = price * (1 - discount_percent / 100)
    if is_member:
        final_price = price_after_first_discount * (1 - 5 / 100)
    else:
        final_price = price_after_first_discount
    return final_price
print(calculate_discount(1000, 10))  # 900.0
print(calculate_discount(500, 20, True))  # 380.0
print(calculate_discount(750, 15, False))  # 637.5