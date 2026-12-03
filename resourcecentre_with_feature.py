# ============================================================
# Resource Centre System
# ===========================================================

MENU_MIN = 0 
MENU_MAX = 5 
TYPE_CAMERA = 1 
TYPE_LAPTOP = 2 
AVAILABLE = "Yes" 
LOANED = "No" 

# Code smell: these single-letter names obscure what each item list contains.
cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


# ---- NEW FEATURE: count how many items are available ----
def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count

#======================================
# Todo: Menu options should have names 
#======================================



def menu():
    # Code smell: choice is vague, and the menu bounds/quit value are numeric literals.
    choice = -1
    # valid choices are 0 to 4 (0 = Quit)
    while not MENU_MIN <= choice <= MENU_MAX: 
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        choice = int(input("Enter your choice >"))
        if not MENU_MIN <= choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return choice


def go():
    # Code smells: this long function handles every menu action; choice, t, and d
    # are vague names, and the action branches repeat headers and item selection.
    choice = menu()
    while choice != 0:

        if choice == 1:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            # Code smells: this selection block is repeated in loan and return,
            # and the item-type choices below use unexplained numeric literals.
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                cameras.append([tag, desc, "Yes", ""])
                print("Digital camera added.")
            elif item_type == 2:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                laptops.append([tag, desc, "Yes", ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif choice == 2:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for item in cameras:
                if item[2] == "Yes":
                    print(item[0], item[1])
            for item in laptops:
                if item[2] == "Yes":
                    print(item[0], item[1])

        elif choice == 3:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                for item in cameras:
                    if item[2] == "Yes":
                        print(item[0], item[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                # Code smell: the loan logic nests loops and conditionals, making it hard to follow.
                for item in cameras:
                    if item[0] == tag:
                        if item[2] == "Yes":
                            item[2] = "No"
                            item[3] = due_date
                            print("Camera", tag, "loaned out.")
            elif item_type == 2:
                for item in laptops:
                    if item[2] == "Yes":
                        print(item[0], item[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for item in laptops:
                    if item[0] == tag:
                        if item[2] == "Yes":
                            item[2] = "No"
                            item[3] = due_date
                            print("Laptop", tag, "loaned out.")
            else:
                print("Invalid item type.")

        elif choice == 4:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                tag = input("Enter asset tag >")
                for item in cameras:
                    if item[0] == tag:
                        item[2] = "Yes"
                        item[3] = ""
                        print("Camera", tag, "returned.")
            elif item_type == 2:
                tag = input("Enter asset tag >")
                for item in laptops:
                    if item[0] == tag:
                        item[2] = "Yes"
                        item[3] = ""
                        print("Laptop", tag, "returned.")
            else:
                print("Invalid item type.")
        elif choice == 5:
            print("")
            print("==============================================")
            print("Items available")
            print("==============================================")
            print("Cameras available:", count_available(cameras))
            print("Laptops available:", count_available(laptops))
        else:
            print("Invalid choice.")

        choice = menu()

    print("Good bye.")




go()
