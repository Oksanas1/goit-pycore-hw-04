from pathlib import Path

path = Path(__file__)

# 1 Завдання
def calculate_salary_stats(file_path):
    total_salary = 0
    developers_count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                name, salary = line.strip().split(",")
                total_salary += float(salary)
                developers_count += 1

        if developers_count == 0:
            return 0,0

        average_salary = total_salary / developers_count

        return total_salary, average_salary

    except (FileNotFoundError, UnicodeDecodeError, ValueError):
        print("Помилка читання файлу або некоректний формат даних.")
        return 0, 0


salary_file = path.with_name("salary_file.txt")
total, average = calculate_salary_stats(salary_file)
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")


# 2 завдання
def get_cats_info(path):
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")

                cat = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats_info.append(cat)

    except (FileNotFoundError, UnicodeDecodeError, ValueError):
         print("Помилка читання файлу або некоректний формат даних.")
         return []

    return cats_info


cats_file = path.with_name("cats_file.txt")
cats_info = get_cats_info(cats_file)
print(cats_info)


# 4 Завдання
def parse_input(user_input):
    parts = user_input.strip().split()
    if not parts:
        return "",

    command, *args = parts
    return command.lower(), *args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args
    if name not in contacts:
        return "Contact not found."

    contacts[name] = phone
    return "Contact updated."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid command."

    return contacts.get(args[0], "Contact not found.")


def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello" and not args:
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all" and not args:
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()

