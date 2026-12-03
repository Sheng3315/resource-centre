# ============================================================
# Resource Centre System
# ============================================================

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
MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

def menu():
    x = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not MENU_MIN <= x <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Display counts")
        print("0. Quit")
        x = int(input("Enter your choice >"))
        if not MENU_MIN <= x <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return x

def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")

def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count

def add_item():
    print_header("Add an item")
    item_type = int(input("Enter item type (1 = Camera, 2 = Laptop) > "))
    tag = input("Enter asset tag > ")
    description = input("Enter description > ")
    new_item = [tag, description, AVAILABLE, ""]
    if item_type == TYPE_CAMERA:
        cameras.append(new_item)
        print("Camera added.")
    elif item_type == TYPE_LAPTOP:
        laptops.append(new_item)
        print("Laptop added.")
    else:
        print("Invalid item type.")

def display_items():
    print_header("Display available items")
    print("CAMERAS")
    print(f"{'Tag':<8}{'Description':<30}{'Available':<12}{'Due date'}")
    for item in cameras:
        print(f"{item[0]:<8}{item[1]:<30}{item[2]:<12}{item[3]}")
    print("")
    print("LAPTOPS")
    print(f"{'Tag':<8}{'Description':<30}{'Available':<12}{'Due date'}")
    for item in laptops:
        print(f"{item[0]:<8}{item[1]:<30}{item[2]:<12}{item[3]}")

def loan_item():
    print_header("Loan an item")
    item_type = int(input("Enter item type (1 = Camera, 2 = Laptop) > "))
    if item_type == TYPE_CAMERA:
        items = cameras
    elif item_type == TYPE_LAPTOP:
        items = laptops
    else:
        print("Invalid item type.")
        return
    tag = input("Enter asset tag > ")
    for item in items:
        if item[0] == tag:
            if item[2] == AVAILABLE:
                due_date = input("Enter due date (dd/mm/yyyy) > ")
                item[2] = LOANED
                item[3] = due_date
                print(tag + " loaned out, due " + due_date + ".")
            else:
                print(tag + " is already on loan.")
            return
    print("Item " + tag + " not found.")

def return_item():
    print_header("Return an item")
    item_type = int(input("Enter item type (1 = Camera, 2 = Laptop) > "))
    if item_type == TYPE_CAMERA:
        items = cameras
    elif item_type == TYPE_LAPTOP:
        items = laptops
    else:
        print("Invalid item type.")
        return
    tag = input("Enter asset tag > ")
    for item in items:
        if item[0] == tag:
            if item[2] == LOANED:
                item[2] = AVAILABLE
                item[3] = ""
                print(tag + " returned.")
            else:
                print(tag + " was not on loan.")
            return
    print("Item " + tag + " not found.")

def display_counts():
    print_header("Display counts")
    print("Cameras available: " + str(count_available(cameras)) + " of " + str(len(cameras)))
    print("Laptops available: " + str(count_available(laptops)) + " of " + str(len(laptops)))

def go():
    choice = menu()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
        choice = menu()
    print("Good bye.")

go()