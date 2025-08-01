def calculate_discount(price, discount_percent):
    # Check if discount is 20% or more
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price

# Prompt user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount = float(input("Enter the discount percentage: "))
    
    # Call the function and calculate final price
    final_price = calculate_discount(original_price, discount)
    
    # Print the result
    print(f"Final price after discount: {final_price:.2f}")
except ValueError:
    print("Please enter valid numeric inputs for price and discount.")