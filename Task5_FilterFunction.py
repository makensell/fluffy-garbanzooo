# Task 5 - Using filter(): Filter Expensive Products

prices = [100, 250, 400, 1200, 50, 2000, 850]

# Create list of prices greater than 500
expensive_prices = list(filter(lambda p: p > 500, prices))

# Create list of prices less than or equal to 500
affordable_prices = list(filter(lambda p: p <= 500, prices))

print("--- Task 5 Outputs ---")
print(f"Prices greater than 500: {expensive_prices}")
print(f"Prices less than or equal to 500: {affordable_prices}")