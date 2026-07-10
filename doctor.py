"""
doctor.py
---------
Defines the Doctor class (a single doctor record) and the
DoctorManager class (handles the collection of doctors: adding,
viewing, searching, updating, and deleting, plus saving to file).
"""

from file_handler import load_data, save_data
from utils import (
    print_header,
    print_table,
    get_non_empty_string,
    get_valid_int,
    get_valid_choice,
    pause,
)

DOCTORS_FILE = "data/doctors.json"


class Doctor:
    """Represents a single doctor."""

    def __init__(self, doctor_id, name, specialization, available_time):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.available_time = available_time

    def to_dict(self):
        """Convert this Doctor object into a dictionary (for JSON storage)."""
        return {
            "doctor_id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "available_time": self.available_time,
        }

    @staticmethod
    def from_dict(data):
        """Create a Doctor object from a dictionary (loaded from JSON)."""
        return Doctor(
            data["doctor_id"],
            data["name"],
            data["specialization"],
            data["available_time"],
        )


class DoctorManager:
    """Manages the full list of doctors: CRUD operations + persistence."""

    def __init__(self, file_path=DOCTORS_FILE):
        self.file_path = file_path
        self.doctors = load_data(self.file_path)

    # ------------------------------------------------------------------
    # Internal helper methods
    # ------------------------------------------------------------------
    def _save(self):
        """Persist the current in-memory doctor list to disk."""
        save_data(self.file_path, self.doctors)

    def id_exists(self, doctor_id):
        """Check whether a given doctor ID already exists."""
        return any(d["doctor_id"] == doctor_id for d in self.doctors)

    def _generate_id(self):
        """Auto-generate the next doctor ID, e.g. D001, D002, ..."""
        if not self.doctors:
            return "D001"
        max_number = max(int(d["doctor_id"][1:]) for d in self.doctors)
        return f"D{max_number + 1:03d}"

    def _find_doctor(self, doctor_id):
        """Return the doctor dictionary matching doctor_id, or None."""
        for doctor in self.doctors:
            if doctor["doctor_id"] == doctor_id:
                return doctor
        return None

    # ------------------------------------------------------------------
    # Public operations (called from the menu)
    # ------------------------------------------------------------------
    def add_doctor(self):
        """Prompt for details and add a new doctor record."""
        print_header("Add New Doctor")

        name = get_non_empty_string("Enter doctor name: ")
        specialization = get_non_empty_string("Enter specialization (e.g. Cardiology): ")
        available_time = get_non_empty_string("Enter available time (e.g. 10:00-14:00): ")

        # ID is auto-generated, which guarantees no duplicates.
        doctor_id = self._generate_id()
        new_doctor = Doctor(doctor_id, name, specialization, available_time)

        self.doctors.append(new_doctor.to_dict())
        self._save()

        print(f"\nDoctor added successfully! Assigned ID: {doctor_id}")

    def view_all_doctors(self):
        """Display all doctors in a formatted table."""
        print_header("All Doctors")
        headers = ["ID", "Name", "Specialization", "Available Time"]
        rows = [
            [d["doctor_id"], d["name"], d["specialization"], d["available_time"]]
            for d in self.doctors
        ]
        print_table(headers, rows)

    def search_doctor(self):
        """Search for a doctor by ID and display the result."""
        print_header("Search Doctor")
        doctor_id = get_non_empty_string("Enter doctor ID to search: ").upper()
        doctor = self._find_doctor(doctor_id)

        if doctor:
            headers = ["ID", "Name", "Specialization", "Available Time"]
            row = [[doctor["doctor_id"], doctor["name"],
                    doctor["specialization"], doctor["available_time"]]]
            print_table(headers, row)
        else:
            print(f"No doctor found with ID '{doctor_id}'.")

    def update_doctor(self):
        """Update an existing doctor's details."""
        print_header("Update Doctor")
        doctor_id = get_non_empty_string("Enter doctor ID to update: ").upper()
        doctor = self._find_doctor(doctor_id)

        if not doctor:
            print(f"No doctor found with ID '{doctor_id}'.")
            return

        print("Leave a field blank to keep its current value.")

        new_name = input(f"Name [{doctor['name']}]: ").strip()
        if new_name:
            doctor["name"] = new_name

        new_specialization = input(f"Specialization [{doctor['specialization']}]: ").strip()
        if new_specialization:
            doctor["specialization"] = new_specialization

        new_available_time = input(f"Available Time [{doctor['available_time']}]: ").strip()
        if new_available_time:
            doctor["available_time"] = new_available_time

        self._save()
        print("Doctor details updated successfully!")

    def delete_doctor(self):
        """Delete a doctor record after confirmation."""
        print_header("Delete Doctor")
        doctor_id = get_non_empty_string("Enter doctor ID to delete: ").upper()
        doctor = self._find_doctor(doctor_id)

        if not doctor:
            print(f"No doctor found with ID '{doctor_id}'.")
            return

        confirm = get_valid_choice(
            f"Are you sure you want to delete Dr. {doctor['name']} ({doctor_id})? (Y/N): ",
            ["Y", "N"],
        )
        if confirm == "Y":
            self.doctors.remove(doctor)
            self._save()
            print("Doctor deleted successfully!")
        else:
            print("Delete cancelled.")

    # ------------------------------------------------------------------
    # Submenu
    # ------------------------------------------------------------------
    def menu(self):
        """Display the Doctor Management submenu in a loop."""
        while True:
            print_header("Doctor Management")
            print("1. Add Doctor")
            print("2. View All Doctors")
            print("3. Search Doctor by ID")
            print("4. Update Doctor")
            print("5. Delete Doctor")
            print("6. Back to Main Menu")

            choice = get_valid_int("Enter your choice: ", 1, 6)

            if choice == 1:
                self.add_doctor()
            elif choice == 2:
                self.view_all_doctors()
            elif choice == 3:
                self.search_doctor()
            elif choice == 4:
                self.update_doctor()
            elif choice == 5:
                self.delete_doctor()
            elif choice == 6:
                break

            pause()
