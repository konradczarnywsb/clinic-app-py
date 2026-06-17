from datetime import datetime
from doctor import Doctor
from patient import Patient


class Appointment:
    _next_id = 1

    def __init__(self, doctor: Doctor, patient: Patient, date: datetime, notes: str = ""):
        self.id = Appointment._next_id
        Appointment._next_id += 1
        self.doctor = doctor
        self.patient = patient
        self.date = date
        self.notes = notes
        self.status = "zaplanowana"

    def cancel(self):
        self.status = "anulowana"

    def complete(self):
        self.status = "zakończona"

    def __str__(self):
        date_str = self.date.strftime("%Y-%m-%d %H:%M")
        return (
            f"[{self.id}] {date_str} | {self.status.upper()}\n"
            f"  Lekarz:  {self.doctor.first_name} {self.doctor.last_name} ({self.doctor.specialization})\n"
            f"  Pacjent: {self.patient.first_name} {self.patient.last_name} (PESEL: {self.patient.pesel})"
            + (f"\n  Notatki: {self.notes}" if self.notes else "")
        )
