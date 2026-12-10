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
    """Display weapons sorted by a selected field."""
    if len(records) == 0:
        print("No weapons available.")
        return

    print("1. Sort by name")
    print("2. Sort by damage")
    print("3. Sort by value")
    print("4. Sort by weapon type")

    choice = input("Sort by: ")

    if choice == "1":
        sorted_records = sorted(records, key=lambda weapon: weapon.name.lower())
    elif choice == "2":
        sorted_records = sorted(records, key=lambda weapon: weapon.damage)
    elif choice == "3":
        sorted_records = sorted(records, key=lambda weapon: weapon.value)
    elif choice == "4":
        sorted_records = sorted(records, key=lambda weapon: weapon.weapon_type.lower())
    else:
        print("Invalid choice.")
        return

    print(f"{'Name':30} {'Damage':>8} {'Caps':>8} {'Type':15}")

    for weapon in sorted_records:
        print(weapon)

def filter_records(records):
    """Display weapons meeting a minimum damage requirement."""
    if len(records) == 0:
        print("No weapons available.")
        return

    try:
        minimum = int(input("Minimum damage: "))
    except ValueError:
        print("Please enter a number.")
        return

    found = False

    print(f"{'Name':30} {'Damage':>8} {'Caps':>8} {'Type':15}")

    for weapon in records:
        if weapon.damage >= minimum:
            print(weapon)
            found = True

    if found == False:
        print("No weapons meet this requirement.")
def compare_weapons(records):
    """Compare two weapons by damage and value."""
    if len(records) < 2:
        print("At least two weapons are required.")
        return

    first_name = input("First weapon: ")
    second_name = input("Second weapon: ")

    first = find_weapon(records, first_name)
    second = find_weapon(records, second_name)

    if first is None or second is None:
        print("Weapon not found.")
        return

    print("\n=== WEAPON COMPARISON ===")
    print(f"{'Name':30} {'Damage':>8} {'Caps':>8} {'Type':15}")
    print(first)
    print(second)

    if first.damage > second.damage:
        print("Highest damage:", first.name)
    elif second.damage > first.damage:
        print("Highest damage:", second.name)
    else:
        print("Both weapons have equal damage.")

    if first.value > 0 and second.value > 0:
        first_ratio = first.damage / first.value
        second_ratio = second.damage / second.value

        print(f"{first.name}: {first_ratio:.4f} damage per cap")
        print(f"{second.name}: {second_ratio:.4f} damage per cap")

        if first_ratio > second_ratio:
            print("Best value:", first.name)
        elif second_ratio > first_ratio:
            print("Best value:", second.name)
        else:
            print("Both weapons offer equal value.")
    else:
        print("Cannot calculate damage per cap for weapons worth zero caps.")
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
    print("6. Filter by damage")
    print("7. Compare weapons")
    print("8. Exit")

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
        filter_records(records)
    elif choice == "7":
        compare_weapons(records)
    elif choice == "8":
        exit_app(records)
        break
    else:
        print("Invalid choice. Try again.")