
# ==========================================================
# Valid Device Status Values
# ==========================================================

VALID_STATUS = [
    "Online",
    "Offline",
    "Under Maintenance"
]


# ==========================================================
# Validate Menu Choice
# ==========================================================

def validate_menu_choice(choice):
    """
    Validate the user's menu selection.

    Parameters:
        choice (str): User input.

    Returns:
        bool:
            True  -> Valid menu option.
            False -> Invalid menu option.
    """

    valid_choices = ["1", "2", "3", "4", "5"]

    return choice in valid_choices


# ==========================================================
# Validate Device Name
# ==========================================================

def validate_device_name(device_name):
    """
    Validate the device name.

    Parameters:
        device_name (str): Device name entered by user.

    Returns:
        bool:
            True  -> Valid device name.
            False -> Invalid device name.
    """

    if not device_name.strip():
        return False

    return True


# ==========================================================
# Validate Room Location
# ==========================================================

def validate_room_location(room):
    """
    Validate the room location.

    Parameters:
        room (str): Room entered by user.

    Returns:
        bool:
            True  -> Valid room.
            False -> Invalid room.
    """

    if not room.strip():
        return False

    return True


# ==========================================================
# Validate Device Status
# ==========================================================

def validate_device_status(status):
    """
    Validate the selected device status.

    Parameters:
        status (str): Device status entered by user.

    Returns:
        bool:
            True  -> Valid status.
            False -> Invalid status.
    """

    return status in VALID_STATUS


# ==========================================================
# Check Duplicate Device
# ==========================================================

def device_exists(device_name, devices):
    """
    Check whether the device already exists.

    Parameters:
        device_name (str): Device name.
        devices (dict): Smart device dictionary.

    Returns:
        bool:
            True  -> Device exists.
            False -> Device does not exist.
    """

    return device_name in devices