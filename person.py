from abc import ABC, abstractmethod


class Person(ABC):
    _next_id = 1

    def __init__(self, first_name: str, last_name: str, phone_number: str):
        self._id = Person._next_id
        Person._next_id += 1
        self._first_name = first_name
        self._last_name = last_name
        self.phone_number = phone_number  # przez setter

    @property
    def id(self) -> int:
        return self._id

    @property
    def first_name(self) -> str:
        return self._first_name

    @property
    def last_name(self) -> str:
        return self._last_name

    @property
    def phone_number(self) -> str:
        return self._phone_number

    @phone_number.setter
    def phone_number(self, value: str):
        if not value or not value.strip():
            raise ValueError("Numer telefonu nie może być pusty.")
        self._phone_number = value.strip()

    @abstractmethod
    def get_info(self) -> str:
        pass

    def __str__(self) -> str:
        return f"[{self._id}] {self._first_name} {self._last_name} ({self._phone_number})"
