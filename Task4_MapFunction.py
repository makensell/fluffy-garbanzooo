prices = [100, 250, 400, 1200, 50]

# Re-using the lambda from Task 3
gst = lambda price: price + (0.18 * price)

# map() returns an iterator, so we wrap it in list() to print it easily
prices_with_gst = list(map(gst, prices))

print("--- Task 4 Outputs ---")
print(f"Original prices: {prices}")
print(f"Prices after GST: {prices_with_gst}")