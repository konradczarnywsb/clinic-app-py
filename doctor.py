from person import Person


class Doctor(Person):
    def __init__(self, first_name: str, last_name: str, phone_number: str, specialization: str, license_number: str):
        super().__init__(first_name, last_name, phone_number)
        self._specialization = specialization
        self._license_number = license_number

    @property
    def specialization(self) -> str:
        return self._specialization

    @property
    def license_number(self) -> str:
        return self._license_number

    def get_info(self) -> str:
        return f"Lekarz | Specjalizacja: {self._specialization} | PWZ: {self._license_number}"

    def __str__(self) -> str:
        return f"{super().__str__()} | {self.get_info()}"
