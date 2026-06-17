from typing import Optional, List
from doctor import Doctor
from patient import Patient
from appointment import Appointment


class Clinic:
    def __init__(self):
        self.doctors: List[Doctor] = []
        self.patients: List[Patient] = []
        self.appointments: List[Appointment] = []

    def add_doctor(self, doctor: Doctor):
        self.doctors.append(doctor)

    def add_patient(self, patient: Patient):
        self.patients.append(patient)

    def add_appointment(self, appointment: Appointment):
        self.appointments.append(appointment)

    def find_doctor_by_id(self, doctor_id: int) -> Optional[Doctor]:
        return next((d for d in self.doctors if d.id == doctor_id), None)

    def find_patient_by_id(self, patient_id: int) -> Optional[Patient]:
        return next((p for p in self.patients if p.id == patient_id), None)
