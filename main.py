from datetime import datetime
from clinic import Clinic
from doctor import Doctor
from patient import Patient
from appointment import Appointment


def input_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Podaj liczbę całkowitą.")


def input_date(prompt: str) -> datetime:
    while True:
        raw = input(prompt + " (DD-MM-RRRR HH:MM): ")
        try:
            return datetime.strptime(raw, "%d-%m-%Y %H:%M")
        except ValueError:
            print("Nieprawidłowy format daty. Użyj: DD-MM-RRRR HH:MM")


def print_separator():
    print("-" * 40)


# --- Lekarze ---

def menu_add_doctor(clinic: Clinic):
    print_separator()
    print("DODAJ LEKARZA")
    first_name = input("Imię: ")
    last_name = input("Nazwisko: ")
    specialization = input("Specjalizacja: ")
    license_number = input("Numer licencji (PWZ): ")
    while True:
        try:
            phone_number = input("Telefon: ")
            doctor = Doctor(first_name, last_name, phone_number, specialization, license_number)
            break
        except ValueError as e:
            print(f"Błąd: {e}")
    clinic.add_doctor(doctor)
    print(f"Dodano lekarza: {doctor}")


def menu_list_doctors(clinic: Clinic):
    print_separator()
    print("LISTA LEKARZY")
    if not clinic.doctors:
        print("Brak lekarzy w systemie.")
        return
    for doctor in clinic.doctors:
        print(doctor)


def menu_doctors(clinic: Clinic):
    options = {
        "1": ("Dodaj lekarza", menu_add_doctor),
        "2": ("Lista lekarzy", menu_list_doctors),
    }
    while True:
        print_separator()
        print("LEKARZE")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Powrót")
        choice = input("Wybór: ").strip()
        if choice == "0":
            break
        elif choice in options:
            options[choice][1](clinic)
        else:
            print("Nieznana opcja.")


# --- Pacjenci ---

def menu_add_patient(clinic: Clinic):
    print_separator()
    print("DODAJ PACJENTA")
    first_name = input("Imię: ")
    last_name = input("Nazwisko: ")
    while True:
        date_of_birth = input("Data urodzenia (DD-MM-RRRR): ")
        try:
            datetime.strptime(date_of_birth, "%d-%m-%Y")
            break
        except ValueError:
            print("Nieprawidłowy format daty. Użyj: DD-MM-RRRR")
    while True:
        try:
            phone_number = input("Telefon: ")
            pesel = input("PESEL: ")
            patient = Patient(first_name, last_name, phone_number, pesel, date_of_birth)
            break
        except ValueError as e:
            print(f"Błąd: {e}")
    clinic.add_patient(patient)
    print(f"Dodano pacjenta: {patient}")


def menu_list_patients(clinic: Clinic):
    print_separator()
    print("LISTA PACJENTÓW")
    if not clinic.patients:
        print("Brak pacjentów w systemie.")
        return
    for patient in clinic.patients:
        print(patient)


def menu_patients(clinic: Clinic):
    options = {
        "1": ("Dodaj pacjenta", menu_add_patient),
        "2": ("Lista pacjentów", menu_list_patients),
    }
    while True:
        print_separator()
        print("PACJENCI")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Powrót")
        choice = input("Wybór: ").strip()
        if choice == "0":
            break
        elif choice in options:
            options[choice][1](clinic)
        else:
            print("Nieznana opcja.")


# --- Wizyty ---

def menu_add_appointment(clinic: Clinic):
    print_separator()
    print("REJESTRACJA WIZYTY")

    if not clinic.doctors:
        print("Brak lekarzy w systemie. Najpierw dodaj lekarza.")
        return
    if not clinic.patients:
        print("Brak pacjentów w systemie. Najpierw dodaj pacjenta.")
        return

    print("Dostępni lekarze:")
    for doctor in clinic.doctors:
        print(f"  {doctor}")

    doctor_id = input_int("ID lekarza: ")
    doctor = clinic.find_doctor_by_id(doctor_id)
    if not doctor:
        print("Nie znaleziono lekarza o podanym ID.")
        return

    print("Dostępni pacjenci:")
    for patient in clinic.patients:
        print(f"  {patient}")

    patient_id = input_int("ID pacjenta: ")
    patient = clinic.find_patient_by_id(patient_id)
    if not patient:
        print("Nie znaleziono pacjenta o podanym ID.")
        return

    date = input_date("Data i godzina wizyty")
    notes = input("Notatki (opcjonalnie, Enter aby pominąć): ").strip()

    appointment = Appointment(doctor, patient, date, notes)
    clinic.add_appointment(appointment)
    print(f"Zarejestrowano wizytę:\n{appointment}")


def menu_list_appointments(clinic: Clinic):
    print_separator()
    print("LISTA WIZYT")
    if not clinic.appointments:
        print("Brak wizyt w systemie.")
        return
    for appointment in clinic.appointments:
        print(appointment)
        print()


def menu_appointments(clinic: Clinic):
    options = {
        "1": ("Zarejestruj wizytę", menu_add_appointment),
        "2": ("Lista wizyt", menu_list_appointments),
    }
    while True:
        print_separator()
        print("WIZYTY")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Powrót")
        choice = input("Wybór: ").strip()
        if choice == "0":
            break
        elif choice in options:
            options[choice][1](clinic)
        else:
            print("Nieznana opcja.")


# --- Wszyscy w systemie (polimorfizm) ---

def menu_all_persons(clinic: Clinic):
    print_separator()
    print("WSZYSCY W SYSTEMIE")
    persons = clinic.doctors + clinic.patients
    if not persons:
        print("Brak osób w systemie.")
        return
    # Polimorfizm: ta sama metoda get_info() wywołana na Person,
    # ale każdy typ (Doctor / Patient) wykonuje ją inaczej.
    for person in persons:
        print(f"{person.first_name} {person.last_name} -> {person.get_info()}")


# --- Menu główne ---

def main():
    clinic = Clinic()
    options = {
        "1": ("Lekarze", menu_doctors),
        "2": ("Pacjenci", menu_patients),
        "3": ("Wizyty", menu_appointments),
        "4": ("Wszyscy w systemie", menu_all_persons),
    }
    while True:
        print_separator()
        print("PRZYCHODNIA — MENU GŁÓWNE")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Wyjście")
        choice = input("Wybór: ").strip()
        if choice == "0":
            print("Do widzenia!")
            break
        elif choice in options:
            options[choice][1](clinic)
        else:
            print("Nieznana opcja.")


if __name__ == "__main__":
    main()
