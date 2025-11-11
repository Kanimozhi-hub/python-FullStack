class Doctor:
    def __init__(self, name, specialization, timing):
        self.name = name
        self.specialization = specialization
        self.timing = timing
    
    def display_info(self):
        print(f"Dr. {self.name} - {self.specialization} (Available: {self.timing})")


class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease
    
    def display_info(self):
        print(f"Patient: {self.name}, Age:{self.age}, Disease: {self.disease}")


class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, name, specialization, timing):
        doctor = Doctor(name, specialization, timing)
        self.doctors.append(doctor)
        print(f"Doctor {name} added successfully!")

    def register_patient(self, name, age, disease):
        patient = Patient(name, age, disease)
        self.patients.append(patient)
        print(f"Patient {name} registered successfully!")

    def book_appointment(self, patient_name, doctor_name):
    
        doctor = next((d for d in self.doctors if d.name == doctor_name), None)
        patient = next((p for p in self.patients if p.name == patient_name), None)

        if doctor and patient:
            self.appointments.append((patient, doctor))
            print(f"Appointment booked for {patient.name} with Dr. {doctor.name}.")
        else:
            print("Doctor or Patient not found!")

    def show_doctors(self):
        print("\n--- List of Doctors ---")
        if not self.doctors:
            print("No doctors available.")
        else:
            for doc in self.doctors:
                doc.display_info()

    def show_appointments(self):
        print("\n--- Appointments ---")
        if not self.appointments:
            print("No appointments booked.")
        else:
            for patient, doctor in self.appointments:
                print(f"{patient.name} → Dr. {doctor.name} ({doctor.specialization})")




hospital = Hospital()

hospital.add_doctor("John", "Cardiologist", "9 AM - 2 PM")
hospital.add_doctor("Priya", "Dermatologist", "10 AM - 4 PM")

hospital.register_patient("Ravi", 30, "Chest pain")
hospital.register_patient("Meena", 25, "Skin allergy")

hospital.book_appointment("Ravi", "John")
hospital.book_appointment("Meena", "Priya")

hospital.show_doctors()
hospital.show_appointments()