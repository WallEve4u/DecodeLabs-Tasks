# Task 1 - To-Do List
# Simple program to add tasks and view them using a list

my_tasks = []

while True:
    print("\n1. Add task")
    print("2. Show tasks")
    print("3. Exit")

    choice = input("What do you want to do? ")

    if choice == "1":
        task = input("What's the task? ")
        my_tasks.append(task)
        print(task, "added to the list")

    elif choice == "2":
        if len(my_tasks) == 0:
            print("No tasks yet")
        else:
            print("Here's your list:")
            for i, t in enumerate(my_tasks):
                print(i + 1, "-", t)

    elif choice == "3":
        print("Bye, here's what you had:")
        for i, t in enumerate(my_tasks):
            print(i + 1, "-", t)
        break

    else:
        print("That's not a valid option, try again")
