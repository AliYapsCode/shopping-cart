food = []
prices = []
total = 0

while True:
    foods = input("Enter the food item (or type 'q' to finish): ")
    if foods == 'q':
        break
    else:
        price = int(input(f"Enter the price for the {foods}: "))
        food.append(foods)
        prices.append(price)
        total = total + price

print("""

-----ITEMS IN YOUR CART-----

""")

for foodie in food:
    print(foodie)

print("-----------------------------------")

print("Total for all the items in the cart is: $", total)
