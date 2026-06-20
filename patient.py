from person import Person
from medical_record import MedicalRecord


class Patient(Person):
    def __init__(self, first_name: str, last_name: str, phone_number: str, pesel: str, date_of_birth: str):
        super().__init__(first_name, last_name, phone_number)
        self.pesel = pesel  # przez setter z walidacją
        self._date_of_birth = date_of_birth
        self._medical_record = MedicalRecord(self._id)  # kompozycja

    @property
    def pesel(self) -> str:
        return self._pesel

    @pesel.setter
    def pesel(self, value: str):
        if not value.isdigit() or len(value) != 11:
            raise ValueError("PESEL musi składać się z dokładnie 11 cyfr.")
        self._pesel = value

    @property
    def date_of_birth(self) -> str:
        return self._date_of_birth

    @property
    def medical_record(self) -> MedicalRecord:
        return self._medical_record

    def get_info(self) -> str:
        return f"Pacjent | PESEL: {self._pesel} | Data ur.: {self._date_of_birth}"

    def __str__(self) -> str:
        return f"{super().__str__()} | {self.get_info()}"
