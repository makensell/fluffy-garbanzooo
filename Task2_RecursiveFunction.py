def factorial(n):
    # Print error for negative numbers
    if n < 0:
        print("Error: Factorial is not defined for negative numbers.")
        return None
        
    # Handle edge cases
    if n == 0 or n == 1:
        return 1
        
    # Recursive call
    return n * factorial(n - 1)

print("--- Task 2 Outputs ---")
print(f"factorial(5) = {factorial(5)}")
print(f"factorial(0) = {factorial(0)}")

print("Testing negative number:")
result = factorial(-3)