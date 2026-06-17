# Aplikacja Przychodni

Konsolowa aplikacja w Pythonie do zarządzania przychodnią. Umożliwia dodawanie lekarzy i pacjentów oraz rejestrację wizyt.

## Uruchomienie

```bash
python3 main.py
```

Wymagany Python 3.8+.

## Struktura plików

```
clinic-app/
├── person.py       # klasa bazowa Person
├── doctor.py       # klasa Doctor (dziedziczy po Person)
├── patient.py      # klasa Patient (dziedziczy po Person)
├── appointment.py  # klasa Appointment (wizyta)
├── clinic.py       # klasa Clinic (rejestr danych)
└── main.py         # menu konsolowe i punkt wejścia
```

## Struktura klas

### `Person` (person.py)

Klasa bazowa dla wszystkich osób w systemie. Pozostałe klasy dziedziczą po niej.

| Pole | Typ | Opis |
|------|-----|------|
| `id` | `int` | Unikalny identyfikator, nadawany automatycznie |
| `first_name` | `str` | Imię |
| `last_name` | `str` | Nazwisko |
| `phone_number` | `str` | Numer telefonu |

---

### `Doctor(Person)` (doctor.py)

Rozszerza `Person` o dane specyficzne dla lekarza.

| Pole | Typ | Opis |
|------|-----|------|
| `specialization` | `str` | Specjalizacja medyczna |
| `license_number` | `str` | Numer licencji (PWZ) |

---

### `Patient(Person)` (patient.py)

Rozszerza `Person` o dane specyficzne dla pacjenta.

| Pole | Typ | Opis |
|------|-----|------|
| `pesel` | `str` | Numer PESEL |
| `date_of_birth` | `str` | Data urodzenia (format DD-MM-RRRR) |

---

### `Appointment` (appointment.py)

Reprezentuje wizytę lekarską — powiązanie lekarza z pacjentem w określonym terminie.

| Pole | Typ | Opis |
|------|-----|------|
| `id` | `int` | Unikalny identyfikator, nadawany automatycznie |
| `doctor` | `Doctor` | Lekarz prowadzący wizytę |
| `patient` | `Patient` | Pacjent |
| `date` | `datetime` | Data i godzina wizyty (format DD-MM-RRRR HH:MM) |
| `notes` | `str` | Notatki (opcjonalne) |
| `status` | `str` | Status: `zaplanowana`, `zakończona`, `anulowana` |

Metody:
- `cancel()` — zmienia status na `anulowana`
- `complete()` — zmienia status na `zakończona`

---

### `Clinic` (clinic.py)

Centralny rejestr danych aplikacji. Przechowuje listy lekarzy, pacjentów i wizyt.

| Metoda | Opis |
|--------|------|
| `add_doctor(doctor)` | Dodaje lekarza do rejestru |
| `add_patient(patient)` | Dodaje pacjenta do rejestru |
| `add_appointment(appointment)` | Dodaje wizytę do rejestru |
| `find_doctor_by_id(id)` | Zwraca lekarza o podanym ID lub `None` |
| `find_patient_by_id(id)` | Zwraca pacjenta o podanym ID lub `None` |

---

## Diagram dziedziczenia

```
Person
├── Doctor
└── Patient

Appointment (kompozycja: zawiera Doctor i Patient)
Clinic      (agregacja: przechowuje listy Doctor, Patient, Appointment)
```

## Działanie programu

Po uruchomieniu wyświetla się menu główne z trzema sekcjami:

```
PRZYCHODNIA — MENU GŁÓWNE
1. Lekarze
2. Pacjenci
3. Wizyty
0. Wyjście
```

### Lekarze

- **Dodaj lekarza** — wprowadzenie imienia, nazwiska, telefonu, specjalizacji i numeru licencji
- **Lista lekarzy** — wyświetlenie wszystkich lekarzy w systemie

### Pacjenci

- **Dodaj pacjenta** — wprowadzenie imienia, nazwiska, telefonu, numeru PESEL i daty urodzenia
- **Lista pacjentów** — wyświetlenie wszystkich pacjentów w systemie

### Wizyty

- **Zarejestruj wizytę** — wybór lekarza i pacjenta z listy (po ID), podanie daty i opcjonalnych notatek
- **Lista wizyt** — wyświetlenie wszystkich zarejestrowanych wizyt ze statusem

### Formaty dat

| Pole | Format | Przykład |
|------|--------|---------|
| Data urodzenia pacjenta | `DD-MM-RRRR` | `15-03-1990` |
| Data i godzina wizyty | `DD-MM-RRRR HH:MM` | `20-06-2026 10:30` |
