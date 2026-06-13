shopping_list = []

def show_menu():
    print("1. Add item")
    print("2. Remove item")
    print("3. View shopping list")
    print("4. Exit")        

while True:
    show_menu()
    choice = input("Enter your choice: ")
    
    if choice == '1':
        item = input("Enter the item to add: ")
        shopping_list.append(item)
        print(f"{item} added to the shopping list.")
    elif choice == '2':
        item = input("Enter the item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} removed from the shopping list.")
        else:
            print(f"{item} not found in the shopping list.")
    elif choice == '3':
        print("Shopping List:")
        items_to_remove = []
        for idx, item in enumerate(shopping_list.copy(), start=1):
            print(f"{idx}. {item}")
            buy = input(f"Do you want to buy {item}? (yes/no): ")
            if buy.lower() == 'yes':
                quantity = int(input(f"How many {item}s do you want to buy? "))
                print(f"You bought {quantity} {item}(s)!")
                items_to_remove.append(item)
        for item in items_to_remove:
            shopping_list.remove(item)
    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

