from collections import UserDict
from datetime import datetime
from pathlib import Path

class Name:
    def __init__(self, value: str): self.value = value

class Phone:
    def __init__(self, value: str): self.value = value

class Birthday:
    def __init__(self, value: str):
        self.value = datetime.strptime(value, "%d.%m.%Y").date()

class Record:
    def __init__(self, name: Name, phones=None, birthday: Birthday | None=None):
        self.name = name
        self.phones = phones or []
        self.birthday = birthday

    def add_phone(self, phone: Phone): 
        self.phones.append(phone)

    def remove_phone(self, phone: str):
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old: str, new: str):
        for p in self.phones:
            if p.value == old:
                p.value = new
                return True
        return False

class AddressBook(UserDict):
    db_path = Path("addressbook.pkl")

    def add_record(self, rec: Record):
        self.data[rec.name.value] = rec

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str) -> bool:
        return self.data.pop(name, None) is not None

    @classmethod
    def set_db(cls, path: str | Path):
        cls.db_path = Path(path)

    def __getstate__(self):
        return self.data

    def __setstate__(self, state):
        self.data = state
