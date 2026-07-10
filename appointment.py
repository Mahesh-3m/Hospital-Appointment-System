"""
appointment.py
--------------
Defines the Appointment class (a single appointment record) and the
AppointmentManager class (handles booking, viewing, searching,
updating, and cancelling appointments, plus saving to file).

The AppointmentManager is given references to the PatientManager and
DoctorManager so it can validate that a patient/doctor ID actually
exists before an appointment is booked.
"""

from file_handler import load_data, save_data
from utils import (
    print_header,
    print_table,
    get_non_empty_string,
    get_valid_int,
    get_valid_choice,
    get_valid_date,
    get_valid_time,
    pause,
)

APPOINTMENTS_FILE = "data/appointments.json"

# Valid statuses an appointment can have.
VALID_STATUSES = ["SCHEDULED", "COMPLETED", "CANCELLED"]


class Appointment:
    """Represents a single appointment."""

    def __init__(self, appointment_id, patient_id, doctor_id,
                 appointment_date, appointment_time, status="SCHEDULED"):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date
        self.appointment_time = appointment_time
        self.status = status

    def to_dict(self):
        """Convert this Appointment object into a dictionary (for JSON storage)."""
        return {
            "appointment_id": self.appointment_id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "appointment_date": self.appointment_date,
            "appointment_time": self.appointment_time,
            "status": self.status,
        }

    @staticmethod
    def from_dict(data):
        """Create an Appointment object from a dictionary (loaded from JSON)."""
        return Appointment(
            data["appointment_id"],
            data["patient_id"],
            data["doctor_id"],
            data["appointment_date"],
            data["appointment_time"],
            data["status"],
        )


class AppointmentManager:
    """Manages the full list of appointments: CRUD operations + persistence."""

    def __init__(self, patient_manager, doctor_manager, file_path=APPOINTMENTS_FILE):
        self.file_path = file_path
        self.appointments = load_data(self.file_path)
        # Kept so we can validate patient_id / doctor_id references.
        self.patient_manager = patient_manager
        self.doctor_manager = doctor_manager

    # ------------------------------------------------------------------
    # Internal helper methods
    # ------------------------------------------------------------------
    def _save(self):
        """Persist the current in-memory appointment list to disk."""
        save_data(self.file_path, self.appointments)

    def _generate_id(self):
        """Auto-generate the next appointment ID, e.g. A001, A002, ..."""
        if not self.appointments:
            return "A001"
        max_number = max(int(a["appointment_id"][1:]) for a in self.appointments)
        return f"A{max_number + 1:03d}"

    def _find_appointment(self, appointment_id):
        """Return the appointment dictionary matching appointment_id, or None."""
        for appointment in self.appointments:
            if appointment["appointment_id"] == appointment_id:
                return appointment
        return None

    # ------------------------------------------------------------------
    # Public operations (called from the menu)
    # ------------------------------------------------------------------
    def book_appointment(self):
        """Prompt for details and book a new appointment."""
        print_header("Book New Appointment")

        # Validate that the patient exists before proceeding.
        patient_id = get_non_empty_string("Enter patient ID: ").upper()
        if not self.patient_manager.id_exists(patient_id):
            print(f"No patient found with ID '{patient_id}'. Please add the "
                  f"patient first (Patient Management > Add Patient).")
            return

        # Validate that the doctor exists before proceeding.
        doctor_id = get_non_empty_string("Enter doctor ID: ").upper()
        if not self.doctor_manager.id_exists(doctor_id):
            print(f"No doctor found with ID '{doctor_id}'. Please add the "
                  f"doctor first (Doctor Management > Add Doctor).")
            return

        appointment_date = get_valid_date("Enter appointment date (YYYY-MM-DD): ")
        appointment_time = get_valid_time("Enter appointment time (HH:MM): ")

        appointment_id = self._generate_id()
        new_appointment = Appointment(
            appointment_id, patient_id, doctor_id,
            appointment_date, appointment_time, "SCHEDULED",
        )

        self.appointments.append(new_appointment.to_dict())
        self._save()

        print(f"\nAppointment booked successfully! Assigned ID: {appointment_id}")

    def view_all_appointments(self):
        """Display all appointments in a formatted table."""
        print_header("All Appointments")
        headers = ["ID", "Patient ID", "Doctor ID", "Date", "Time", "Status"]
        rows = [
            [a["appointment_id"], a["patient_id"], a["doctor_id"],
             a["appointment_date"], a["appointment_time"], a["status"]]
            for a in self.appointments
        ]
        print_table(headers, rows)

    def search_appointment(self):
        """Search for an appointment by ID and display the result."""
        print_header("Search Appointment")
        appointment_id = get_non_empty_string("Enter appointment ID to search: ").upper()
        appointment = self._find_appointment(appointment_id)

        if appointment:
            headers = ["ID", "Patient ID", "Doctor ID", "Date", "Time", "Status"]
            row = [[appointment["appointment_id"], appointment["patient_id"],
                    appointment["doctor_id"], appointment["appointment_date"],
                    appointment["appointment_time"], appointment["status"]]]
            print_table(headers, row)
        else:
            print(f"No appointment found with ID '{appointment_id}'.")

    def update_appointment(self):
        """Update an existing appointment's date, time, or status."""
        print_header("Update Appointment")
        appointment_id = get_non_empty_string("Enter appointment ID to update: ").upper()
        appointment = self._find_appointment(appointment_id)

        if not appointment:
            print(f"No appointment found with ID '{appointment_id}'.")
            return

        print("Leave a field blank to keep its current value.")

        new_date = input(f"Date [{appointment['appointment_date']}] (YYYY-MM-DD): ").strip()
        if new_date:
            try:
                from datetime import datetime
                datetime.strptime(new_date, "%Y-%m-%d")
                appointment["appointment_date"] = new_date
            except ValueError:
                print("Invalid date format. Keeping previous value.")

        new_time = input(f"Time [{appointment['appointment_time']}] (HH:MM): ").strip()
        if new_time:
            try:
                from datetime import datetime
                datetime.strptime(new_time, "%H:%M")
                appointment["appointment_time"] = new_time
            except ValueError:
                print("Invalid time format. Keeping previous value.")

        new_status = input(
            f"Status [{appointment['status']}] (SCHEDULED/COMPLETED/CANCELLED): "
        ).strip().upper()
        if new_status:
            if new_status in VALID_STATUSES:
                appointment["status"] = new_status
            else:
                print("Invalid status entered. Keeping previous value.")

        self._save()
        print("Appointment updated successfully!")

    def cancel_appointment(self):
        """Cancel an appointment (sets its status to CANCELLED)."""
        print_header("Cancel Appointment")
        appointment_id = get_non_empty_string("Enter appointment ID to cancel: ").upper()
        appointment = self._find_appointment(appointment_id)

        if not appointment:
            print(f"No appointment found with ID '{appointment_id}'.")
            return

        if appointment["status"] == "CANCELLED":
            print("This appointment is already cancelled.")
            return

        confirm = get_valid_choice(
            f"Are you sure you want to cancel appointment {appointment_id}? (Y/N): ",
            ["Y", "N"],
        )
        if confirm == "Y":
            appointment["status"] = "CANCELLED"
            self._save()
            print("Appointment cancelled successfully!")
        else:
            print("Cancel action aborted.")

    # ------------------------------------------------------------------
    # Submenu
    # ------------------------------------------------------------------
    def menu(self):
        """Display the Appointment Management submenu in a loop."""
        while True:
            print_header("Appointment Management")
            print("1. Book Appointment")
            print("2. View All Appointments")
            print("3. Search Appointment by ID")
            print("4. Update Appointment")
            print("5. Cancel Appointment")
            print("6. Back to Main Menu")

            choice = get_valid_int("Enter your choice: ", 1, 6)

            if choice == 1:
                self.book_appointment()
            elif choice == 2:
                self.view_all_appointments()
            elif choice == 3:
                self.search_appointment()
            elif choice == 4:
                self.update_appointment()
            elif choice == 5:
                self.cancel_appointment()
            elif choice == 6:
                break

            pause()
