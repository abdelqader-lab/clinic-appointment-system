from datetime import datetime, timedelta  # my trick

class Patient:
    def __init__(self, name, diagnosis):
        self.name = name
        self.diagnosis = diagnosis
        self.appointments = []  # ليست المواعيد الخاصة بالعيان

    def add_appointment(self, appointment):
        # في كود  هنا  هيتربط تحت 
        self.appointments.append(appointment)

    def __str__(self):  # override 
        return f"Patient:{self.name} | Diagnosis:{self.diagnosis}"


class Doctor:
    def __init__(self, name, av_days):
        self.name = name
        self.av_days = av_days
        self.schedule = []  # متنساش بعد ما تخلص تسميه لمجموعات المواعيد حد شرطك فوق

    def add_appointment(self, appointment):  # حقوق الدكاتره
        if self.schedule:
            last_appt = self.schedule[-1]
            # الجلسة 45 دقيقة + راحة 10 دقايق = 55 دقيقة
            if appointment.time < last_appt.time + timedelta(minutes=55):
                raise ValueError("Doctor must have at least 45 minutes session + 10 minutes break between patients."
                                 " ارحم الدكاترة شويه يا اخي ")
        self.schedule.append(appointment)

    def __str__(self):
        return f"Name : {self.name} | avalable_days {self.av_days}"


class Appointment:
    def __init__(self, date, time, doctor, patient):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
        self.feedback = ""  # التقييم اهم حاجة عشان لو في ملاحظات على الدكتور من العيان
        self.notes = ""     # عشان تفتكر المرة الجايه هتعمل ايه ومتنساش حاجة يا دكتور

    def dr_notes(self, notes, plan_update=None):
        self.notes = notes
        if plan_update:
            self.notes += f" next session : {plan_update}"

    def pat_feedback(self, feedback):
        self.feedback = feedback

    def __str__(self):  # override
        return (f"Appointment: {self.date} {self.time.strftime('%H:%M')} "
                f"Doctor: {self.doctor.name}, Patient: {self.patient.name}")  # new trick


class Clinic:
    def __init__(self, name):
        self.name = name
        self.doctors = []
        self.patients = []
        self.appointments = []

    def your_doctor(self, doctor):
        self.doctors.append(doctor)

    def the_Patient(self, patient):
        self.patients.append(patient)

    # AI part 
    def book_appointment(self, patient, doctor, date, time):  # بصه على مواعيد و الحجز
        appointment_obj = Appointment(date, time, doctor, patient)
        doctor.add_appointment(appointment_obj)
        patient.add_appointment(appointment_obj)
        self.appointments.append(appointment_obj)
        return appointment_obj

    def show_doctor_schedule(self, doctor_name):  # الدكتور يشوف مواعيده 
        for doc in self.doctors:
            if doc.name == doctor_name:
                return [str(appt) for appt in doc.schedule]
        return []

    def show_patient_history(self, patient_name):  # و العيان نشوف سجله
        for pat in self.patients:
            if pat.name == patient_name:
                return [str(appt) + f"\nNotes: {appt.notes}\nFeedback: {appt.feedback}"
                        for appt in pat.appointments]
        return []
