# AI disclosure: ai helped create the JUST the menu

from my_record import Weapon, load_records, save_records


def find_weapon(records, name):
    """Find a weapon by its name."""
    for weapon in records:
        if weapon.name.lower() == name.lower():
            return weapon
    return None


def add_record(records):
    """Add a new weapon."""
    name = input("Weapon name: ")

    if find_weapon(records, name) is not None:
        print("Weapon already exists.")
        return

    try:
        damage = int(input("Damage: "))
        value = int(input("Value in caps: "))
    except ValueError:
        print("Please enter a number.")
        return

    if damage < 0 or value < 0:
        print("Damage and value cannot be negative.")
        return

    weapon_type = input("Weapon type: ")
    weapon = Weapon(name, damage, value, weapon_type)
    records.append(weapon)
    save_records(records)
    print("Weapon added successfully.")


def update_record(records):
    """Update an existing weapon."""
    name = input("Weapon name: ")
    weapon = find_weapon(records, name)

    if weapon is None:
        print("Weapon not found.")
        return

    try:
        damage = int(input("New damage: "))
        value = int(input("New value: "))
    except ValueError:
        print("Please enter a number.")
        return

    if damage < 0 or value < 0:
        print("Damage and value cannot be negative.")
        return

    weapon.set_damage(damage)
    weapon.set_value(value)
    weapon.weapon_type = input("New weapon type: ")
    save_records(records)
    print("Weapon updated successfully.")


def remove_record(records):
    """Remove a weapon after confirmation."""
    name = input("Weapon name: ")
    weapon = find_weapon(records, name)

    if weapon is None:
        print("Weapon not found.")
        return

    confirm = input(f"Remove {weapon.name}? (y/n): ")

    if confirm.lower() == "y":
        records.remove(weapon)
        save_records(records)
        print("Weapon removed.")
    else:
        print("Removal cancelled.")


def search_records(records):
    """Search for a weapon by name."""
    name = input("Weapon name: ")
    weapon = find_weapon(records, name)

    if weapon is None:
        print("Weapon not found.")
    else:
        print(weapon)


def display_all(records):
    """Display all saved weapons."""
    if len(records) == 0:
        print("No weapons available.")
        return

    print(f"{'Name':30} {'Damage':>8} {'Caps':>8} {'Type':15}")

    for weapon in records:
        print(weapon)


def exit_app(records):
    """Save records before exiting."""
    save_records(records)
    print("Thank you for using Project Vegas.")


records = load_records()

while True:
    print("\n=== PROJECT VEGAS ===")
    print("1. Add a weapon")
    print("2. Update a weapon")
    print("3. Remove a weapon")
    print("4. Search for a weapon")
    print("5. Display all weapons")
    print("6. Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_record(records)
    elif choice == "2":
        update_record(records)
    elif choice == "3":
        remove_record(records)
    elif choice == "4":
        search_records(records)
    elif choice == "5":
        display_all(records)
    elif choice == "6":
        exit_app(records)
        break
    else:
        print("Invalid choice. Try again.")