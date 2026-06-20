from typing import List


class MedicalRecord:
    def __init__(self, patient_id: int):
        self._patient_id = patient_id
        self._notes: List[str] = []

    @property
    def patient_id(self) -> int:
        return self._patient_id

    def add_note(self, note: str):
        if not note.strip():
            raise ValueError("Notatka nie może być pusta.")
        self._notes.append(note.strip())

    def get_notes(self) -> List[str]:
        return list(self._notes)

    def __str__(self) -> str:
        if not self._notes:
            return "Brak notatek w karcie pacjenta."
        lines = "\n  ".join(f"{i + 1}. {n}" for i, n in enumerate(self._notes))
        return f"Karta pacjenta [{self._patient_id}]:\n  {lines}"
