def calc_tuition(credits, district):
    if district == "I":
        return credits * 250
    else:
        return credits * 550

total_tuition = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter the student last name: ")
    credits = int(input("Enter the credit hours: "))
    district = input("Enter the district code (I or O): ").upper()

    tuition = calc_tuition(credits, district)
    total_tuition = total_tuition + tuition

    print(f"Last name: {last_name}")
    print(f"Tuition owed: ${tuition:,.2f}")

    response = input("Do you want to enter another student? (Yes/No): ")

print(f"Total tuition owed: ${total_tuition:,.2f}")
