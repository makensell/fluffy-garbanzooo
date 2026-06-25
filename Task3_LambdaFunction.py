# Task 3 - Lambda Function: GST Calculator

# Basic GST Lambda
gst = lambda price: price + (0.18 * price)

print("--- Task 3 Outputs ---")
print(f"Price after GST (Original 100): {gst(100)}")

# Extra: Compute final price after GST + discount together
# Logic: Apply discount first, then apply GST to the discounted price
final_price_calc = lambda price, discount: (price - (price * (discount / 100))) * 1.18

print(f"Price after 10% discount and 18% GST (Original 100): {final_price_calc(100, 10)}")