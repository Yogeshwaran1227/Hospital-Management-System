# 🩺 SPSY Hospital Management System

A full-stack hospital management app built with **Streamlit**, **MySQL**, and **Python**. Supports doctor, patient, appointment, and billing management with role-based (admin) access control.

## Features

- **Dashboard** — live counts of doctors, patients, appointments, and bills
- **Doctors** — add, view, edit, and delete doctor records
- **Patients** — add, view, edit, and delete patient records, including medical history
- **Appointments** — schedule appointments with **double-booking prevention** (a doctor cannot be booked twice for the same date and time, enforced both at the application layer and with a database `UNIQUE` constraint)
- **Billing** — generate and view bills linked to appointments
- **Admin authentication** — write access (add/edit/delete) is gated behind an admin login; credentials are loaded from Streamlit secrets, never hardcoded

## Tech Stack

- **Frontend:** Streamlit
- **Backend / Data layer:** Python, `mysql-connector-python`, pandas
- **Database:** MySQL

## Project Structure

```
hospital-management-system/
├── hospital_web.py               # Streamlit UI and page logic
├── Hospital.py                   # Database access layer (CRUD functions)
├── schema.sql                    # MySQL schema (tables + constraints)
├── requirements.txt              # Python dependencies
├── .streamlit/
│   └── secrets.toml.example      # Template for local secrets (copy → secrets.toml)
└── .gitignore
```

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/hospital-management-system.git
cd hospital-management-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up the database
```bash
mysql -u root -p < schema.sql
```

### 4. Configure secrets
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```
Edit `.streamlit/secrets.toml` with your admin login and MySQL credentials. This file is gitignored and will never be committed.

### 5. Run the app
```bash
streamlit run hospital_web.py
```

## Design Notes

- **Credentials management:** admin and database credentials are loaded via `st.secrets` rather than hardcoded, so the app is safe to keep in a public repo.
- **Double-booking prevention:** appointment scheduling checks doctor availability before insert (`is_doctor_available`), and a `UNIQUE(doctor_id, appointment_date, appointment_time)` constraint at the database level guards against race conditions.
- **Parameterized queries:** all SQL queries use parameter placeholders (`%s`), not string formatting, to prevent SQL injection.

## Possible Extensions

- Search/filter on the Doctors and Patients views
- Appointment status transitions (Scheduled → Completed → Cancelled)
- Structured `available_days` field (multi-select instead of free text)
- Export dashboard data to CSV/PDF

## License

MIT — feel free to use this as a reference or starting point for your own project.
