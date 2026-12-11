def calc_average(hits, at_bats):
    return hits / at_bats

count = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter the player last name: ")
    hits = int(input("Enter the number of hits: "))
    at_bats = int(input("Enter the number of at bats: "))

    average = calc_average(hits, at_bats)
    count = count + 1

    print(f"Last name: {last_name}")
    print(f"Batting average: {average:.3f}")

    response = input("Do you want to enter another player? (Yes/No): ")

print(f"Number of players: {count}")
