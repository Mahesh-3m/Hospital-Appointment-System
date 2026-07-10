"""
utils.py
--------
Helper functions shared across the whole project:
    - Input validation (strings, integers, phone numbers, dates, times)
    - Console display helpers (headers, formatted tables)

Keeping these in one place avoids repeating the same validation code
in patient.py, doctor.py, and appointment.py.
"""

from datetime import datetime


def print_header(title):
    """Print a consistent, decorated section header."""
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def get_non_empty_string(prompt):
    """
    Keep asking the user for input until a non-empty string is given.

    Parameters:
        prompt (str): The message shown to the user.

    Returns:
        str: A validated, non-empty string (leading/trailing spaces removed).
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_valid_int(prompt, min_value=None, max_value=None):
    """
    Keep asking the user for input until a valid integer within the
    optional min/max range is given.

    Parameters:
        prompt (str): The message shown to the user.
        min_value (int, optional): Minimum acceptable value.
        max_value (int, optional): Maximum acceptable value.

    Returns:
        int: A validated integer.
    """
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if min_value is not None and value < min_value:
                print(f"Value must be at least {min_value}.")
                continue
            if max_value is not None and value > max_value:
                print(f"Value must be at most {max_value}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_choice(prompt, valid_choices):
    """
    Keep asking the user for input until it matches one of the valid
    choices (case-insensitive).

    Parameters:
        prompt (str): The message shown to the user.
        valid_choices (list): List of acceptable string values.

    Returns:
        str: The chosen value in uppercase.
    """
    valid_choices_upper = [choice.upper() for choice in valid_choices]
    while True:
        value = input(prompt).strip().upper()
        if value in valid_choices_upper:
            return value
        print(f"Invalid choice. Please choose one of {valid_choices}.")


def get_valid_phone(prompt):
    """
    Keep asking the user for input until a valid 10-digit phone number
    is given.

    Parameters:
        prompt (str): The message shown to the user.

    Returns:
        str: A validated 10-digit phone number as a string.
    """
    while True:
        phone = input(prompt).strip()
        if phone.isdigit() and len(phone) == 10:
            return phone
        print("Invalid phone number. Please enter exactly 10 digits.")


def get_valid_date(prompt):
    """
    Keep asking the user for input until a valid date in YYYY-MM-DD
    format is given.

    Parameters:
        prompt (str): The message shown to the user.

    Returns:
        str: A validated date string in YYYY-MM-DD format.
    """
    while True:
        date_text = input(prompt).strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g. 2026-07-15).")


def get_valid_time(prompt):
    """
    Keep asking the user for input until a valid time in HH:MM
    (24-hour) format is given.

    Parameters:
        prompt (str): The message shown to the user.

    Returns:
        str: A validated time string in HH:MM format.
    """
    while True:
        time_text = input(prompt).strip()
        try:
            datetime.strptime(time_text, "%H:%M")
            return time_text
        except ValueError:
            print("Invalid time format. Please use HH:MM in 24-hour form (e.g. 14:30).")


def print_table(headers, rows):
    """
    Print a neatly formatted table to the console.

    Parameters:
        headers (list): Column header names.
        rows (list of lists): Each inner list is one row of values.
    """
    if not rows:
        print("No records found.")
        return

    # Calculate the width needed for each column (based on the widest
    # value in that column, including the header itself).
    column_widths = []
    for col_index, header in enumerate(headers):
        max_width = len(str(header))
        for row in rows:
            cell_length = len(str(row[col_index]))
            if cell_length > max_width:
                max_width = cell_length
        column_widths.append(max_width + 2)  # add padding

    # Build and print the header row.
    header_line = "".join(str(h).ljust(w) for h, w in zip(headers, column_widths))
    print(header_line)
    print("-" * sum(column_widths))

    # Print each data row.
    for row in rows:
        row_line = "".join(str(cell).ljust(w) for cell, w in zip(row, column_widths))
        print(row_line)


def pause():
    """Pause the program until the user presses Enter."""
    input("\nPress Enter to continue...")
