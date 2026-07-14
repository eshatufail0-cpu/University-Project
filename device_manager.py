
from data import devices
from validation import (
    validate_device_name,
    validate_room_location,
    validate_device_status,
    device_exists,
)

# ==========================================================
# Constants
# ==========================================================

TABLE_WIDTH = 75

STATUS_OPTIONS = {
    "1": "Online",
    "2": "Offline",
    "3": "Under Maintenance",
}

def add_device():
    """
    Add a new smart device to the system.
    """

    while True:
        device_name = input("Enter Device Name: ").strip()

        if not validate_device_name(device_name):
            print("\nError: Device name cannot be empty.\n")
            continue

        if device_exists(device_name, devices):
            print("\nError: Device already exists.\n")
            continue

        break

    while True:
        room = input("Enter Room Location: ").strip()

        if not validate_room_location(room):
            print("\nError: Room cannot be empty.\n")
            continue

        break

    devices[device_name] = {
        "room": room,
        "status": "Online",
    }

    print("\nDevice added successfully.\n")

# ==========================================================
# Update Device Status
# ==========================================================

def update_device_status():
    """
    Update the status of an existing smart device.
    """

    while True:
        device_name = input("Enter Device Name: ").strip()

        if not device_exists(device_name, devices):
            print("\nError: Device not found.\n")
            continue

        break

    print(f"\nCurrent Status : {devices[device_name]['status']}")

    print("\nSelect New Status")
    print("1. Online")
    print("2. Offline")
    print("3. Under Maintenance")

    while True:
        choice = input("\nEnter your choice (1-3): ").strip()

        if choice not in STATUS_OPTIONS:
            print("\nError: Invalid status selection.\n")
            continue

        new_status = STATUS_OPTIONS[choice]

        if validate_device_status(new_status):
            break

    devices[device_name]["status"] = new_status

    print("\nDevice status updated successfully.\n")


def view_device_list():
    """
    Display all smart devices stored in the system.
    """

    if not devices:
        print("\nNo Devices Available.\n")
        return

    print("\n" + "=" * TABLE_WIDTH)

    print(
        "{:<30} {:<20} {:<22}".format(
            "Device Name",
            "Room Location",
            "Status",
        )
    )

    print("=" * TABLE_WIDTH)

    for device_name, details in devices.items():

        print(
            "{:<30} {:<20} {:<22}".format(
                device_name,
                details["room"],
                details["status"],
            )
        )

    print("=" * TABLE_WIDTH)
    print()

def search_device():
    """
    Search for a smart device by its name.
    """

    while True:

        device_name = input("\nEnter Device Name: ").strip()

        if device_exists(device_name, devices):

            print("\n" + "=" * 45)
            print("           Device Details")
            print("=" * 45)

            print(f"Device Name   : {device_name}")
            print(f"Room Location : {devices[device_name]['room']}")
            print(f"Status        : {devices[device_name]['status']}")

            print("=" * 45)
            print()

            return

        print("\nError: Device not found.")

        while True:

            choice = input(
                "Do you want to search again? (Y/N): "
            ).strip().upper()

            if choice == "Y":
                break

            if choice == "N":
                return

            print("Invalid choice. Please enter Y or N.")