import streamlit as st
from datetime import datetime, date, time as time_cls

from clinic_backend import Doctor, Patient, Appointment, Clinic

st.set_page_config(page_title="ELSAFWA CLINIC", page_icon="🏥", layout="wide")

# ------------------ Persistent state (Clinic instance lives across reruns) ------------------
if "clinic" not in st.session_state:
    st.session_state.clinic = Clinic("ELSAFWA CLINIC")

clinic: Clinic = st.session_state.clinic

st.title(f"🏥 {clinic.name}")

tab_register, tab_book, tab_schedule, tab_history = st.tabs(
    ["👤 Register", "📅 Book Appointment", "🗓️ Doctor Schedule", "📋 Patient History"]
)

# ------------------ Tab 1: Register doctors & patients ------------------
with tab_register:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Register a Doctor")
        with st.form("add_doctor_form", clear_on_submit=True):
            doc_name = st.text_input("Doctor name")
            av_days = st.multiselect(
                "Available days",
                ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            )
            submitted_doc = st.form_submit_button("Add Doctor")
            if submitted_doc:
                if not doc_name:
                    st.error("Please enter a doctor name.")
                elif any(d.name == doc_name for d in clinic.doctors):
                    st.error(f"A doctor named '{doc_name}' already exists.")
                else:
                    clinic.your_doctor(Doctor(doc_name, av_days))
                    st.success(f"Doctor '{doc_name}' registered.")

        if clinic.doctors:
            st.caption("Registered doctors:")
            for d in clinic.doctors:
                st.write(f"- {d}")

    with col2:
        st.subheader("Register a Patient")
        with st.form("add_patient_form", clear_on_submit=True):
            pat_name = st.text_input("Patient name")
            diagnosis = st.text_input("Diagnosis")
            submitted_pat = st.form_submit_button("Add Patient")
            if submitted_pat:
                if not pat_name:
                    st.error("Please enter a patient name.")
                elif any(p.name == pat_name for p in clinic.patients):
                    st.error(f"A patient named '{pat_name}' already exists.")
                else:
                    clinic.the_Patient(Patient(pat_name, diagnosis))
                    st.success(f"Patient '{pat_name}' registered.")

        if clinic.patients:
            st.caption("Registered patients:")
            for p in clinic.patients:
                st.write(f"- {p}")

# ------------------ Tab 2: Book appointments (with validation) ------------------
with tab_book:
    st.subheader("Book an Appointment")

    if not clinic.doctors or not clinic.patients:
        st.info("Please register at least one doctor and one patient first.")
    else:
        doctor_names = [d.name for d in clinic.doctors]
        patient_names = [p.name for p in clinic.patients]

        chosen_doctor_name = st.selectbox("Doctor", doctor_names)
        chosen_patient_name = st.selectbox("Patient", patient_names)
        appt_date = st.date_input("Date", value=date.today())
        appt_time = st.time_input("Time", value=time_cls(10, 0))

        if st.button("Book Appointment"):
            doctor_obj = next(d for d in clinic.doctors if d.name == chosen_doctor_name)
            patient_obj = next(p for p in clinic.patients if p.name == chosen_patient_name)

            # Appointment.time is compared as a datetime in Doctor.add_appointment,
            # so we combine date + time into a full datetime, exactly as the
            # original backend script does.
            appt_datetime = datetime.combine(appt_date, appt_time)

            try:
                new_appt = clinic.book_appointment(patient_obj, doctor_obj, appt_date, appt_datetime)
                st.success(f"Booked: {new_appt}")
            except ValueError as e:
                st.error(str(e))

# ------------------ Tab 3: View doctor schedules ------------------
with tab_schedule:
    st.subheader("Doctor Schedule")

    if not clinic.doctors:
        st.info("No doctors registered yet.")
    else:
        doctor_names = [d.name for d in clinic.doctors]
        chosen_doctor_name = st.selectbox("Select doctor", doctor_names, key="schedule_doctor")

        schedule = clinic.show_doctor_schedule(chosen_doctor_name)
        if schedule:
            for line in schedule:
                st.write(f"🕐 {line}")
        else:
            st.info(f"No appointments scheduled for {chosen_doctor_name} yet.")

# ------------------ Tab 4: View patient history (notes + feedback) ------------------
with tab_history:
    st.subheader("Patient History")

    if not clinic.patients:
        st.info("No patients registered yet.")
    else:
        patient_names = [p.name for p in clinic.patients]
        chosen_patient_name = st.selectbox("Select patient", patient_names, key="history_patient")

        history = clinic.show_patient_history(chosen_patient_name)
        if not history:
            st.info(f"No appointment history for {chosen_patient_name} yet.")
        else:
            patient_obj = next(p for p in clinic.patients if p.name == chosen_patient_name)
            for appt in patient_obj.appointments:
                with st.expander(str(appt)):
                    with st.form(f"notes_form_{id(appt)}"):
                        notes = st.text_area("Doctor notes", value=appt.notes)
                        plan_update = st.text_input("Next session plan (optional)")
                        feedback = st.text_area("Patient feedback", value=appt.feedback)
                        save = st.form_submit_button("Save")
                        if save:
                            appt.dr_notes(notes, plan_update if plan_update else None)
                            appt.pat_feedback(feedback)
                            st.success("Saved.")
