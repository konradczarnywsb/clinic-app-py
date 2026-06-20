from datetime import datetime
from doctor import Doctor
from patient import Patient


class Appointment:
    _next_id = 1

    def __init__(self, doctor: Doctor, patient: Patient, date: datetime, notes: str = ""):
        self._id = Appointment._next_id
        Appointment._next_id += 1
        self._doctor = doctor
        self._patient = patient
        self._date = date
        self._notes = notes
        self._status = "zaplanowana"

    @property
    def id(self) -> int:
        return self._id

    @property
    def doctor(self) -> Doctor:
        return self._doctor

    @property
    def patient(self) -> Patient:
        return self._patient

    @property
    def date(self) -> datetime:
        return self._date

    @property
    def notes(self) -> str:
        return self._notes

    @property
    def status(self) -> str:
        return self._status

    def cancel(self):
        self._status = "anulowana"

    def complete(self):
        self._status = "zakończona"

    def __str__(self) -> str:
        date_str = self._date.strftime("%d-%m-%Y %H:%M")
        return (
            f"[{self._id}] {date_str} | {self._status.upper()}\n"
            f"  Lekarz:  {self._doctor.first_name} {self._doctor.last_name} ({self._doctor.specialization})\n"
            f"  Pacjent: {self._patient.first_name} {self._patient.last_name} (PESEL: {self._patient.pesel})"
            + (f"\n  Notatki: {self._notes}" if self._notes else "")
        )
