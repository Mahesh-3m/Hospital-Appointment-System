# Hospital Appointment System

A simple, menu-driven **console-based** Hospital Appointment System built with
core Python only (no external libraries, no web frameworks). Data is stored
permanently in JSON files, so records are preserved between runs.

## Features

- **Patient Management** — Add, view, search, update, and delete patients.
- **Doctor Management** — Add, view, search, update, and delete doctors.
- **Appointment Management** — Book, view, search, update, and cancel
  appointments (with validation that the patient and doctor IDs exist).
- Auto-generated, unique IDs (`P001`, `D001`, `A001`, ...) — no duplicates.
- Input validation for names, ages, phone numbers, dates, and times.
- Data displayed in neat, aligned console tables.
- All changes are saved to disk immediately (JSON files under `data/`).
- Data is loaded automatically every time the program starts.
- Graceful handling of invalid menu choices and unexpected errors.

## Project Structure

```
Hospital_Appointment_System/
│── main.py            # Entry point: main menu and program flow
│── patient.py          # Patient class + PatientManager (CRUD)
│── doctor.py            # Doctor class + DoctorManager (CRUD)
│── appointment.py       # Appointment class + AppointmentManager (CRUD)
│── file_handler.py      # Generic JSON load/save helper functions
│── utils.py             # Input validation & console display helpers
│── data/
│     ├── patients.json
│     ├── doctors.json
│     └── appointments.json
└── README.md
```

## Requirements

- Python 3.7 or later (no external/third-party packages required).

## How to Run

1. Make sure all files above are in the same folder, with the `data/`
   subfolder alongside them.
2. Open a terminal in the `Hospital_Appointment_System` folder.
3. Run:

   ```bash
   python main.py
   ```

4. Use the on-screen menus to navigate:

   ```
   ======== Hospital Appointment System ========
   1. Patient Management
   2. Doctor Management
   3. Appointment Management
   4. Exit
   ```

## Notes on Design

- **IDs are auto-generated** (e.g. `P001`, `D001`, `A001`) to guarantee
  uniqueness and keep data entry simple for beginners.
- **Appointments reference Patient and Doctor IDs.** Before booking an
  appointment, the system checks that both IDs already exist — add the
  patient/doctor first if you see a "not found" message.
- **Updating a record**: press Enter on any field to keep its current
  value; only fields you type something into are changed.
- **Deleting/Cancelling** always asks for a Y/N confirmation first.
- All data lives in human-readable JSON files inside `data/`, so you can
  open them directly to inspect or back up your records.

## Example Workflow

1. Patient Management → Add Patient → fill in name/age/gender/phone.
2. Doctor Management → Add Doctor → fill in name/specialization/available time.
3. Appointment Management → Book Appointment → enter the patient ID and
   doctor ID you just created, plus a date and time.
4. Appointment Management → View All Appointments → confirm it was saved.

Enjoy exploring and extending the system!
