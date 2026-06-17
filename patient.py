from person import Person


class Patient(Person):
    def __init__(self, first_name: str, last_name: str, phone_number: str, pesel: str, date_of_birth: str):
        super().__init__(first_name, last_name, phone_number)
        self.pesel = pesel
        self.date_of_birth = date_of_birth

    def __str__(self):
        return f"{super().__str__()} | PESEL: {self.pesel} | Data urodzenia: {self.date_of_birth}"
