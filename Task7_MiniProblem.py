def add_price(prices_list, price):
    prices_list.append(price)

def get_average_price(prices_list):
    if len(prices_list) == 0:
        return 0
        
    total = 0
    # Writing out the loop logic to demonstrate understanding
    for p in prices_list:
        total = total + p
        
    return total / len(prices_list)

def get_max_price(prices_list):
    if len(prices_list) == 0:
        return 0
        
    highest = 0
    # Writing out the loop logic instead of using max()
    for p in prices_list:
        if p > highest:
            highest = p
            
    return highest

# Main Menu Program
my_prices = []

while True:
    print("\n--- Menu ---")
    print("1 -> Add price")
    print("2 -> Show average price")
    print("3 -> Show highest price")
    print("q -> Quit")
    
    choice = input("Choose an option: ")
    
    if choice == 'q':
        print("Exiting program...")
        break
        
    elif choice == '1':
        new_price = input("Enter a price to add: ")
        if new_price.isdigit():
            add_price(my_prices, int(new_price))
            print("Price added!")
        else:
            print("Error: Please enter a valid number.")
            
    elif choice == '2':
        avg = get_average_price(my_prices)
        print(f"The average price is: {avg}")
        
    elif choice == '3':
        maximum = get_max_price(my_prices)
        print(f"The highest price is: {maximum}")
        
    else:
        print("Invalid choice. Try again.")