"""
patient.py
----------
Defines the Patient class (a single patient record) and the
PatientManager class (handles the collection of patients: adding,
viewing, searching, updating, and deleting, plus saving to file).
"""

from file_handler import load_data, save_data
from utils import (
    print_header,
    print_table,
    get_non_empty_string,
    get_valid_int,
    get_valid_choice,
    get_valid_phone,
    pause,
)

PATIENTS_FILE = "data/patients.json"


class Patient:
    """Represents a single patient."""

    def __init__(self, patient_id, name, age, gender, phone):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone

    def to_dict(self):
        """Convert this Patient object into a dictionary (for JSON storage)."""
        return {
            "patient_id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "phone": self.phone,
        }

    @staticmethod
    def from_dict(data):
        """Create a Patient object from a dictionary (loaded from JSON)."""
        return Patient(
            data["patient_id"],
            data["name"],
            data["age"],
            data["gender"],
            data["phone"],
        )


class PatientManager:
    """Manages the full list of patients: CRUD operations + persistence."""

    def __init__(self, file_path=PATIENTS_FILE):
        self.file_path = file_path
        # self.patients is kept as a list of dictionaries in memory,
        # mirroring exactly what is stored in the JSON file.
        self.patients = load_data(self.file_path)

    # ------------------------------------------------------------------
    # Internal helper methods
    # ------------------------------------------------------------------
    def _save(self):
        """Persist the current in-memory patient list to disk."""
        save_data(self.file_path, self.patients)

    def id_exists(self, patient_id):
        """Check whether a given patient ID already exists."""
        return any(p["patient_id"] == patient_id for p in self.patients)

    def _generate_id(self):
        """Auto-generate the next patient ID, e.g. P001, P002, ..."""
        if not self.patients:
            return "P001"
        max_number = max(int(p["patient_id"][1:]) for p in self.patients)
        return f"P{max_number + 1:03d}"

    def _find_patient(self, patient_id):
        """Return the patient dictionary matching patient_id, or None."""
        for patient in self.patients:
            if patient["patient_id"] == patient_id:
                return patient
        return None

    # ------------------------------------------------------------------
    # Public operations (called from the menu)
    # ------------------------------------------------------------------
    def add_patient(self):
        """Prompt for details and add a new patient record."""
        print_header("Add New Patient")

        name = get_non_empty_string("Enter patient name: ")
        age = get_valid_int("Enter age: ", min_value=0, max_value=150)
        gender = get_valid_choice("Enter gender (M/F/O): ", ["M", "F", "O"])
        phone = get_valid_phone("Enter 10-digit phone number: ")

        # ID is auto-generated, which guarantees no duplicates.
        patient_id = self._generate_id()
        new_patient = Patient(patient_id, name, age, gender, phone)

        self.patients.append(new_patient.to_dict())
        self._save()

        print(f"\nPatient added successfully! Assigned ID: {patient_id}")

    def view_all_patients(self):
        """Display all patients in a formatted table."""
        print_header("All Patients")
        headers = ["ID", "Name", "Age", "Gender", "Phone"]
        rows = [
            [p["patient_id"], p["name"], p["age"], p["gender"], p["phone"]]
            for p in self.patients
        ]
        print_table(headers, rows)

    def search_patient(self):
        """Search for a patient by ID and display the result."""
        print_header("Search Patient")
        patient_id = get_non_empty_string("Enter patient ID to search: ").upper()
        patient = self._find_patient(patient_id)

        if patient:
            headers = ["ID", "Name", "Age", "Gender", "Phone"]
            row = [[patient["patient_id"], patient["name"], patient["age"],
                    patient["gender"], patient["phone"]]]
            print_table(headers, row)
        else:
            print(f"No patient found with ID '{patient_id}'.")

    def update_patient(self):
        """Update an existing patient's details."""
        print_header("Update Patient")
        patient_id = get_non_empty_string("Enter patient ID to update: ").upper()
        patient = self._find_patient(patient_id)

        if not patient:
            print(f"No patient found with ID '{patient_id}'.")
            return

        print("Leave a field blank to keep its current value.")

        new_name = input(f"Name [{patient['name']}]: ").strip()
        if new_name:
            patient["name"] = new_name

        new_age = input(f"Age [{patient['age']}]: ").strip()
        if new_age:
            if new_age.isdigit() and 0 <= int(new_age) <= 150:
                patient["age"] = int(new_age)
            else:
                print("Invalid age entered. Keeping previous value.")

        new_gender = input(f"Gender [{patient['gender']}]: ").strip().upper()
        if new_gender:
            if new_gender in ("M", "F", "O"):
                patient["gender"] = new_gender
            else:
                print("Invalid gender entered. Keeping previous value.")

        new_phone = input(f"Phone [{patient['phone']}]: ").strip()
        if new_phone:
            if new_phone.isdigit() and len(new_phone) == 10:
                patient["phone"] = new_phone
            else:
                print("Invalid phone entered. Keeping previous value.")

        self._save()
        print("Patient details updated successfully!")

    def delete_patient(self):
        """Delete a patient record after confirmation."""
        print_header("Delete Patient")
        patient_id = get_non_empty_string("Enter patient ID to delete: ").upper()
        patient = self._find_patient(patient_id)

        if not patient:
            print(f"No patient found with ID '{patient_id}'.")
            return

        confirm = get_valid_choice(
            f"Are you sure you want to delete {patient['name']} ({patient_id})? (Y/N): ",
            ["Y", "N"],
        )
        if confirm == "Y":
            self.patients.remove(patient)
            self._save()
            print("Patient deleted successfully!")
        else:
            print("Delete cancelled.")

    # ------------------------------------------------------------------
    # Submenu
    # ------------------------------------------------------------------
    def menu(self):
        """Display the Patient Management submenu in a loop."""
        while True:
            print_header("Patient Management")
            print("1. Add Patient")
            print("2. View All Patients")
            print("3. Search Patient by ID")
            print("4. Update Patient")
            print("5. Delete Patient")
            print("6. Back to Main Menu")

            choice = get_valid_int("Enter your choice: ", 1, 6)

            if choice == 1:
                self.add_patient()
            elif choice == 2:
                self.view_all_patients()
            elif choice == 3:
                self.search_patient()
            elif choice == 4:
                self.update_patient()
            elif choice == 5:
                self.delete_patient()
            elif choice == 6:
                break

            pause()
