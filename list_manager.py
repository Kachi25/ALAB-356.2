# Create an empty list
numbers = []

# Keep displaying the menu until the user quits
while True:
    print("\nList Management Menu")
    print("a. Add a number")
    print("b. Remove a number")
    print("c. Display the list")
    print("d. Quit")

    choice = input("Choose an option: ").lower()

    if choice == "a":
        try:
            number = int(input("Enter a number: "))
            numbers.append(number)
            print("Number added successfully.")

        except ValueError:
            print("Error: Please enter a valid integer.")

    elif choice == "b":
        try:
            index = int(input("Enter the index to remove: "))
            removed = numbers.pop(index)
            print("Removed number:", removed)

        except ValueError:
            print("Error: Please enter a valid integer.")

        except IndexError:
            print("Error: Invalid index. Please try again.")

    elif choice == "c":
        print("Current list:", numbers)

    elif choice == "d":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose a, b, c, or d.")