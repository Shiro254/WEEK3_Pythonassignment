# To calculate discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 15:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

# Main program
try:
    # Get user input
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(price, discount_percent)

    # Print the result
    print("The final price is:", final_price)

except ValueError:
    print("Please enter valid numbers for price and discount.")
