def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price - (price * discount_percent/100)
    else:
        return price
    

price = int(input("Enter the original price: "))
discount_percent = int(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)
print(f"The final price after discount is: {final_price}")
