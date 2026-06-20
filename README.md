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
├── person.py          # abstrakcyjna klasa bazowa Person
├── doctor.py          # klasa Doctor (dziedziczy po Person)
├── patient.py         # klasa Patient (dziedziczy po Person)
├── medical_record.py  # klasa MedicalRecord (kompozycja z Patient)
├── appointment.py     # klasa Appointment (wizyta)
├── clinic.py          # klasa Clinic (rejestr danych)
└── main.py            # menu konsolowe i punkt wejścia
```

## Struktura klas

### `Person` (person.py) — klasa abstrakcyjna

Abstrakcyjna klasa bazowa dla wszystkich osób w systemie. Nie można tworzyć jej obiektów bezpośrednio. Definiuje kontrakt `get_info()`, który muszą zrealizować klasy pochodne.

| Pole | Typ | Dostęp | Opis |
|------|-----|--------|------|
| `_id` | `int` | tylko getter | Unikalny identyfikator, nadawany automatycznie |
| `_first_name` | `str` | tylko getter | Imię |
| `_last_name` | `str` | tylko getter | Nazwisko |
| `_phone_number` | `str` | getter + setter | Numer telefonu — setter waliduje, czy nie jest pusty |

Metody:
- `get_info()` — metoda abstrakcyjna, zaimplementowana inaczej w każdej klasie pochodnej (polimorfizm)

---

### `Doctor(Person)` (doctor.py)

Rozszerza `Person` o dane specyficzne dla lekarza.

| Pole | Typ | Dostęp | Opis |
|------|-----|--------|------|
| `_specialization` | `str` | tylko getter | Specjalizacja medyczna |
| `_license_number` | `str` | tylko getter | Numer licencji (PWZ) |

Metody:
- `get_info()` → `"Lekarz | Specjalizacja: X | PWZ: Y"`

---

### `Patient(Person)` (patient.py)

Rozszerza `Person` o dane specyficzne dla pacjenta. W konstruktorze tworzy obiekt `MedicalRecord` (kompozycja).

| Pole | Typ | Dostęp | Opis |
|------|-----|--------|------|
| `_pesel` | `str` | getter + setter | PESEL — setter waliduje dokładnie 11 cyfr |
| `_date_of_birth` | `str` | tylko getter | Data urodzenia (format DD-MM-RRRR) |
| `_medical_record` | `MedicalRecord` | tylko getter | Karta pacjenta tworzona automatycznie przy rejestracji |

Metody:
- `get_info()` → `"Pacjent | PESEL: X | Data ur.: Y"`

---

### `MedicalRecord` (medical_record.py)

Karta pacjenta — tworzona automatycznie wewnątrz konstruktora `Patient` (relacja kompozycji, cykl życia powiązany z pacjentem).

| Pole | Typ | Dostęp | Opis |
|------|-----|--------|------|
| `_patient_id` | `int` | tylko getter | ID pacjenta, do którego należy karta |
| `_notes` | `List[str]` | brak bezpośredniego | Lista notatek medycznych |

Metody:
- `add_note(note)` — dodaje notatkę, waliduje czy nie jest pusta
- `get_notes()` — zwraca kopię listy notatek

---

### `Appointment` (appointment.py)

Reprezentuje wizytę lekarską. Przyjmuje obiekty `Doctor` i `Patient` jako parametry konstruktora (relacja agregacji).

| Pole | Typ | Dostęp | Opis |
|------|-----|--------|------|
| `_id` | `int` | tylko getter | Unikalny identyfikator, nadawany automatycznie |
| `_doctor` | `Doctor` | tylko getter | Lekarz prowadzący wizytę |
| `_patient` | `Patient` | tylko getter | Pacjent |
| `_date` | `datetime` | tylko getter | Data i godzina wizyty |
| `_notes` | `str` | tylko getter | Notatki (opcjonalne) |
| `_status` | `str` | tylko getter | Status wizyty — zmieniany wyłącznie przez metody |

Metody:
- `cancel()` — zmienia status na `"anulowana"`
- `complete()` — zmienia status na `"zakończona"`

---

### `Clinic` (clinic.py)

Centralny rejestr danych aplikacji. Przechowuje kolekcje lekarzy, pacjentów i wizyt (relacja agregacji).

| Metoda | Opis |
|--------|------|
| `add_doctor(doctor)` | Dodaje lekarza do rejestru |
| `add_patient(patient)` | Dodaje pacjenta do rejestru |
| `add_appointment(appointment)` | Dodaje wizytę do rejestru |
| `find_doctor_by_id(id)` | Zwraca lekarza o podanym ID lub `None` |
| `find_patient_by_id(id)` | Zwraca pacjenta o podanym ID lub `None` |

---

## Diagram dziedziczenia i relacji

```
              Person (ABC)
             /            \
         Doctor          Patient ──kompozycja──> MedicalRecord
              \          /
               Appointment  (agregacja: przyjmuje Doctor i Patient)

Clinic  (agregacja: przechowuje listy Doctor[], Patient[], Appointment[])
```

### Relacje między klasami

| Relacja | Między | Opis |
|---------|--------|------|
| Dziedziczenie | `Person → Doctor`, `Person → Patient` | Doctor i Patient dziedziczą pola i kontrakt Person |
| Kompozycja | `Patient → MedicalRecord` | MedicalRecord tworzony w konstruktorze Patient, nieodłączny od pacjenta |
| Agregacja | `Appointment → Doctor, Patient` | Wizyta przechowuje referencje do niezależnie istniejących obiektów |
| Kolekcja | `Clinic → Doctor[], Patient[], Appointment[]` | Clinic zarządza listami obiektów |
| Abstrakcja | `Person (ABC) → Doctor, Patient` | Person definiuje kontrakt `get_info()`, klasy pochodne go realizują |

---

## Zasady OOP zastosowane w projekcie

### Enkapsulacja
Wszystkie pola są prywatne (`_pole`). Dostęp przez właściwości (`@property`):
- Pola tylko do odczytu mają wyłącznie getter (np. `id`, `first_name`)
- Pola z walidacją mają getter i setter (np. `phone_number` — sprawdza niepustość, `pesel` — sprawdza 11 cyfr)
- Status wizyty można zmienić wyłącznie przez metody `cancel()` i `complete()`

### Abstrakcja
`Person` dziedziczy po `ABC` i deklaruje abstrakcyjną metodę `get_info()`. Nie można utworzyć obiektu klasy `Person` bezpośrednio — wymusza to implementację kontraktu w klasach pochodnych.

### Polimorfizm
Metoda `get_info()` jest wywoływana na liście obiektów typu `Person`, ale każdy typ wykonuje ją inaczej:
```python
for person in clinic.doctors + clinic.patients:  # List[Person]
    print(person.get_info())

# Doctor:  "Lekarz | Specjalizacja: Kardiologia | PWZ: 12345"
# Patient: "Pacjent | PESEL: 12345678901 | Data ur.: 15-03-1990"
```

---

## Działanie programu

Po uruchomieniu wyświetla się menu główne:

```
PRZYCHODNIA — MENU GŁÓWNE
1. Lekarze
2. Pacjenci
3. Wizyty
4. Wszyscy w systemie
0. Wyjście
```

### Lekarze
- **Dodaj lekarza** — wprowadzenie imienia, nazwiska, telefonu, specjalizacji i numeru licencji
- **Lista lekarzy** — wyświetlenie wszystkich lekarzy w systemie

### Pacjenci
- **Dodaj pacjenta** — wprowadzenie imienia, nazwiska, daty urodzenia, telefonu i numeru PESEL (walidowany)
- **Lista pacjentów** — wyświetlenie wszystkich pacjentów w systemie

### Wizyty
- **Zarejestruj wizytę** — wybór lekarza i pacjenta z listy (po ID), podanie daty i opcjonalnych notatek
- **Lista wizyt** — wyświetlenie wszystkich zarejestrowanych wizyt ze statusem

### Wszyscy w systemie
Demonstracja polimorfizmu — wyświetla wszystkich lekarzy i pacjentów, wywołując `get_info()` na każdym obiekcie. Ta sama metoda zwraca różne informacje w zależności od typu obiektu.

### Formaty dat

| Pole | Format | Przykład |
|------|--------|---------|
| Data urodzenia pacjenta | `DD-MM-RRRR` | `15-03-1990` |
| Data i godzina wizyty | `DD-MM-RRRR HH:MM` | `20-06-2026 10:30` |

### Walidacja danych

| Pole | Reguła |
|------|--------|
| Telefon | Nie może być pusty |
| PESEL | Dokładnie 11 cyfr |
| Daty | Muszą być w podanym formacie |

## Użycie AI  

Stworzenie dokumentacji na podstawie analizy kodu
