"""
main.py
-------
Entry point of the Hospital Appointment System.

Responsibilities:
    - Load all data when the program starts (handled inside each manager).
    - Show the main menu and route the user to the correct submenu.
    - Handle unexpected errors gracefully so the program never crashes
      the user's terminal session.
"""

from patient import PatientManager
from doctor import DoctorManager
from appointment import AppointmentManager
from utils import print_header, get_valid_int, pause


def main_menu(patient_manager, doctor_manager, appointment_manager):
    """Display the main menu and dispatch to the correct module."""
    while True:
        print_header("Hospital Appointment System")
        print("1. Patient Management")
        print("2. Doctor Management")
        print("3. Appointment Management")
        print("4. Exit")

        choice = get_valid_int("Enter your choice: ", 1, 4)

        if choice == 1:
            patient_manager.menu()
        elif choice == 2:
            doctor_manager.menu()
        elif choice == 3:
            appointment_manager.menu()
        elif choice == 4:
            print("\nThank you for using the Hospital Appointment System. Goodbye!")
            break


def main():
    """Set up all managers (this also loads data from JSON files) and
    start the main menu loop. Any unexpected error is caught here so
    the program exits cleanly instead of showing a raw traceback."""
    try:
        # Creating each manager automatically loads its JSON data file
        # (and creates the file if it does not exist yet).
        patient_manager = PatientManager()
        doctor_manager = DoctorManager()
        appointment_manager = AppointmentManager(patient_manager, doctor_manager)

        main_menu(patient_manager, doctor_manager, appointment_manager)

    except KeyboardInterrupt:
        # Lets the user press Ctrl+C to exit cleanly instead of seeing
        # an ugly traceback.
        print("\n\nProgram interrupted by user. Exiting safely...")
    except Exception as error:  # noqa: BLE001 - top-level safety net
        # Catch-all for any unforeseen error so the program never
        # crashes ungracefully; data saved before the error remains intact.
        print(f"\nAn unexpected error occurred: {error}")
        print("The program will now close.")


if __name__ == "__main__":
    main()
