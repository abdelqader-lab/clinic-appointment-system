# 🏥 Clinic Appointment System

A simple clinic management system built with Python (OOP) and a Streamlit web interface.

## Features

- Register doctors (with available days) and patients (with diagnosis)
- Book appointments with automatic validation (45-minute session + 10-minute break between patients)
- View doctor schedules — see all upcoming appointments for a specific doctor
- View patient history — track notes and feedback for each visit

## Tech Stack

- Backend: Python (Object-Oriented Programming)
- Frontend: [Streamlit](https://streamlit.io)

## Project Structure
├── app.py               # Streamlit frontend
├── clinic_backend.py    # Core OOP backend classes (Doctor, Patient, Appointment, Clinic)
└── requirements.txt     # Python dependencies

## Run Locally
`bash
pip install -r requirements.txt
streamlit run app.py

 ## Author
Abdelqader — Instant Mentor Course Project
