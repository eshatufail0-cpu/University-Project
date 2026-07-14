# ==========================================================
# Import Required Modules
# ==========================================================

from validation import validate_menu_choice

from device_manager import (
    add_device,
    update_device_status,
    view_device_list,
    search_device
)


# ==========================================================
# Display Welcome Screen
# ==========================================================

def display_welcome():
    """
    Display the welcome message.
    """

    print("=" * 60)
    print("       SMART HOME DEVICE MANAGER")
    print("         Bright Minds Academy")
    print("=" * 60)
    print()


# ==========================================================
# Display Main Menu
# ==========================================================

def display_menu():
    """
    Display the application menu.
    """

    print("\n========== MAIN MENU ==========")
    print("1. Add New Device")
    print("2. Update Device Status")
    print("3. View Device List")
    print("4. Search Device")
    print("5. Exit")
    print("=" * 31)


# ==========================================================
# Main Program
# ==========================================================

def main():
    """
    Main program function.
    """

    display_welcome()

    while True:

        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if not validate_menu_choice(choice):

            print("\nError: Invalid menu choice.")
            print("Please enter a number between 1 and 5.\n")

            continue

        if choice == "1":

            print("\n----- Add New Device -----")
            add_device()

        elif choice == "2":

            print("\n----- Update Device Status -----")
            update_device_status()

        elif choice == "3":

            print("\n----- View Device List -----")
            view_device_list()

        elif choice == "4":

            print("\n----- Search Device -----")
            search_device()

        elif choice == "5":

            print("\n==========================================")
            print("Thank You for Using Smart Home Device Manager")
            print("Program Terminated Successfully.")
            print("==========================================")

            break


# ==========================================================
# Program Entry Point
# ==========================================================

if __name__ == "__main__":
    main()