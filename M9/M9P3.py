def calc_mpg(miles, gallons):
    return miles / gallons

count = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    city = input("Enter the destination city: ")
    miles = float(input("Enter the miles travelled: "))
    gallons = float(input("Enter the gallons used: "))

    mpg = calc_mpg(miles, gallons)
    count = count + 1

    print(f"City: {city}")
    print(f"Miles: {miles:.1f}")
    print(f"MPG: {mpg:.2f}")

    response = input("Do you want to enter another trip? (Yes/No): ")

print(f"Number of trips: {count}")
