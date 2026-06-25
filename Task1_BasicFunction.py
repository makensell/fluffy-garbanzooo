def apply_discount(price, discount_percent=5):
    # Extra: Ensure discount never exceeds 60%
    if discount_percent > 60:
        discount_percent = 60
        
    discount_amount = (price * discount_percent) / 100
    final_price = price - discount_amount
    return final_price

print("--- Task 1 Outputs ---")
# Test with provided discount
print(f"Price 1000 with 10% discount: {apply_discount(1000, 10)}")

# Test with default discount (5%)
print(f"Price 500 with default discount: {apply_discount(500)}")

# Test extra condition
print(f"Price 1000 with 80% discount (capped at 60%): {apply_discount(1000, 80)}")