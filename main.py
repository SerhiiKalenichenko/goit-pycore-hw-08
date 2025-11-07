import atexit
import pickle
from pathlib import Path
from models import AddressBook, Name, Phone, Birthday, Record

DB_FILE = Path("addressbook.pkl")
AddressBook.set_db(DB_FILE)

def load_data() -> AddressBook:
    if DB_FILE.exists():
        with open(DB_FILE, "rb") as f:
            book = pickle.load(f)
            if isinstance(book, AddressBook):
                return book
    return AddressBook()

def save_data(book: AddressBook):
    with open(DB_FILE, "wb") as f:
        pickle.dump(book, f, protocol=pickle.HIGHEST_PROTOCOL)

def handle_add(book: AddressBook, args: list[str]):
    name = Name(args[0])
    rec = book.find(name.value) or Record(name)
    if len(args) >= 2: rec.add_phone(Phone(args[1]))
    if len(args) == 3: rec.birthday = Birthday(args[2])
    book.add_record(rec)
    return "OK"

def handle_change(book: AddressBook, args: list[str]):
    name, old, new = args
    rec = book.find(name)
    if not rec: return "Not found"
    return "OK" if rec.edit_phone(old, new) else "Phone not found"

def handle_delete(book: AddressBook, args: list[str]):
    return "OK" if book.delete(args[0]) else "Not found"

def handle_phone(book: AddressBook, args: list[str]):
    rec = book.find(args[0])
    if not rec: return "Not found"
    phones = ", ".join(p.value for p in rec.phones) or "-"
    bday = rec.birthday.value.strftime("%d.%m.%Y") if rec.birthday else "-"
    return f"{rec.name.value}: {phones}; birthday: {bday}"

def handle_show_all(book: AddressBook, _):
    if not book.data: return "Empty"
    lines = []
    for rec in book.values():
        phones = ", ".join(p.value for p in rec.phones) or "-"
        bday = rec.birthday.value.strftime("%d.%m.%Y") if rec.birthday else "-"
        lines.append(f"{rec.name.value}: {phones}; birthday: {bday}")
    return "\n".join(lines)

def main():
    book = load_data()
    atexit.register(save_data, book)

    commands = {
        "add": handle_add,           # add <name> <phone> [dd.mm.yyyy]
        "change": handle_change,     # change <name> <old_phone> <new_phone>
        "delete": handle_delete,     # delete <name>
        "phone": handle_phone,       # phone <name>
        "show": handle_show_all,     # show
        "save": lambda b, _: (save_data(b), "Saved")[1],
        "load": lambda _, __: "Already loaded on start",
        "exit": None,
        "close": None
    }

    while True:
        try:
            raw = input(">>> ").strip()
            if not raw: continue
            cmd, *args = raw.split()
            if cmd in ("exit", "close"):
                save_data(book)
                print("Bye")
                break
            handler = commands.get(cmd)
            if not handler:
                print("Unknown command")
                continue
            print(handler(book, args))
        except KeyboardInterrupt:
            save_data(book)
            print("\nBye")
            break

if __name__ == "__main__":
    main()
