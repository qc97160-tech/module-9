def calc_total(quantity, price):
    total = quantity * price
    if total > 10000:
        total = total - total * 0.10
    return total

sum_total = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    quantity = int(input("Enter the quantity: "))
    price = float(input("Enter the price: "))

    total = calc_total(quantity, price)
    sum_total = sum_total + total

    print(f"Quantity: {quantity}")
    print(f"Price: ${price:,.2f}")
    print(f"Total: ${total:,.2f}")

    response = input("Do you want to enter another item? (Yes/No): ")

print(f"Total extended price: ${sum_total:,.2f}")
