def get_rate(job_code):
    if job_code == "L":
        return 25
    elif job_code == "A":
        return 30
    elif job_code == "J":
        return 50
    else:
        return 0

total_pay = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter the employee last name: ")
    job_code = input("Enter the job code (L, A, J): ").upper()
    hours = float(input("Enter the hours worked: "))

    rate = get_rate(job_code)

    if hours > 40:
        gross_pay = 40 * rate + (hours - 40) * rate * 1.5
    else:
        gross_pay = hours * rate

    total_pay = total_pay + gross_pay

    print(f"Last name: {last_name}")
    print(f"Gross pay: ${gross_pay:,.2f}")

    response = input("Do you want to enter another employee? (Yes/No): ")

print(f"Total gross pay: ${total_pay:,.2f}")
