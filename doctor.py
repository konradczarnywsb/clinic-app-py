from person import Person


class Doctor(Person):
    def __init__(self, first_name: str, last_name: str, phone_number: str, specialization: str, license_number: str):
        super().__init__(first_name, last_name, phone_number)
        self.specialization = specialization
        self.license_number = license_number

    def __str__(self):
        return f"{super().__str__()} | Specjalizacja: {self.specialization} | Nr licencji: {self.license_number}"
