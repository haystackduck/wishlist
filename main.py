import re

def add_item():
    while True:
        item_name = input("Enter item name: ").strip().title()
        try:
            item_cost = float(input("Enter item cost: ").strip())
            item_quantity = int(input("Enter item quantity: ").strip())
            break
        except ValueError:
            print('Invalid input.\n')
    print(f"{item_name} added to your wishlist.")
    with open("wishlist.txt", "a") as file:
        file.write(f"x{item_quantity} {item_name}: ${item_cost:.2f}\n")

def remove_item():
    item_name = input("Enter item name: ").lower()
    item_removed = False
    with open("wishlist.txt", "r") as file:
        lis = list(file.readlines())
        for i in lis:
            if re.search(f" {item_name}:", i.lower()):
                lis.remove(i)
                item_removed = True
                print('Item successfully removed.')
                break
    with open("wishlist.txt", "w") as file:
        file.writelines(lis)
    if not item_removed:
        print('No item found with that name.')

def read_wishlist():
    with open("wishlist.txt", "r") as file:
        tracker = ''
        for x in file.readlines():
            print(x, end="")
            tracker += x
        if tracker == '':
            print('No items wishlisted.')

def main_menu():
    while True:
        print("\n-----Welcome to Wishlist!-----")
        print('1. Add item')
        print('2. Remove item')
        print('3. Read Wishlist')
        print('4. Exit')
        choice = input("Enter choice (1-4): ").strip()
        if choice == '1':
            add_item()
        elif choice == '2':
            remove_item()
        elif choice == '3':
            read_wishlist()
        elif choice == '4':
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main_menu()