from decorators import input_error
from constants import Command
from config import ERRORS, MESSAGES

@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    name, phone = args
    contacts[name] = phone
    return MESSAGES["contact_added"]

@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return MESSAGES["contact_updated"]

@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    name = args[0]
    return contacts[name]

@input_error
def show_all(contacts: dict[str, str]) -> str:
    if not contacts:
        return MESSAGES["no_contacts"]
    result = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(result)

@input_error
def execute_command(command: str, args: list[str], contacts: dict[str, str]) -> str:
    if command == Command.HELLO.value:
        return MESSAGES["hello"]
    elif command == Command.ADD.value:
        return add_contact(args, contacts)
    elif command == Command.CHANGE.value:
        return change_contact(args, contacts)
    elif command == Command.PHONE.value:
        return show_phone(args, contacts)
    elif command == Command.ALL.value:
        return show_all(contacts)
    else:
        raise ValueError(ERRORS["invalid_command"])
