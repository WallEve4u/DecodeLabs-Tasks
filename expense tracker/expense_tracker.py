# Task 2 - Expense Tracker
# Keeps adding up expenses until user types quit

total = 0
count = 0

print("Expense Tracker")
print("Type an amount to add it, or type quit to stop\n")

while True:
    entry = input("Enter expense: ")

    if entry.lower() == "quit":
        break

    try:
        amount = float(entry)
    except ValueError:
        print("That's not a number, try again")
        continue

    if amount < 0:
        print("Can't be negative")
        continue

    total = total + amount
    count += 1
    print("Total so far:", total)

print("\nDone.")
print("Expenses entered:", count)
print("Total spent:", total)
