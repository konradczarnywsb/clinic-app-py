class Person:
    _next_id = 1

    def __init__(self, first_name: str, last_name: str, phone_number: str):
        self.id = Person._next_id
        Person._next_id += 1
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number

    def __str__(self):
        return f"[{self.id}] {self.first_name} {self.last_name} ({self.phone_number})"
