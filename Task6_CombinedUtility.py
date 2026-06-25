def process_prices(prices):
    # 2. Use map + lambda to apply 10% discount
    discounted_prices = list(map(lambda p: p - (p * 0.10), prices))
    
    # 3. Use filter to keep only discounted prices above 300
    filtered_prices = list(filter(lambda p: p > 300, discounted_prices))
    
    # 4. Return both lists
    return discounted_prices, filtered_prices

print("--- Task 6 Outputs ---")
test_prices = [100, 500, 900, 50, 750]

disc_list, filt_list = process_prices(test_prices)

print(f"Original list: {test_prices}")
print(f"discounted_prices: {disc_list}")
print(f"filtered_prices: {filt_list}")