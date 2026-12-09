# AI disclosure: ai helped create (some but not ALL) the record class and CSV functions.

import csv


class Weapon:
    """Represents a weapon in Fallout: New Vegas."""

    def __init__(self, name, damage, value, weapon_type):
        """Create a weapon with its information."""
        self.name = name
        self.damage = 0
        self.value = 0
        self.weapon_type = weapon_type
        self.set_damage(damage)
        self.set_value(value)

    def __str__(self):
        """Return the weapon information in an aligned row."""
        return f"{self.name:30} {self.damage:8} {self.value:8} {self.weapon_type:15}"

    def set_damage(self, damage):
        """Prevent negative weapon damage."""
        if damage < 0:
            return False
        self.damage = damage
        return True

    def set_value(self, value):
        """Prevent negative weapon value."""
        if value < 0:
            return False
        self.value = value
        return True


def save_records(records):
    """Save all weapons to the CSV file."""
    with open("records.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "damage", "value", "weapon_type"])

        for weapon in records:
            writer.writerow([
                weapon.name,
                weapon.damage,
                weapon.value,
                weapon.weapon_type
            ])


def load_records():
    """Load saved weapons from the CSV file."""
    records = []

    try:
        with open("records.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                weapon = Weapon(
                    row[0],
                    int(row[1]),
                    int(row[2]),
                    row[3]
                )
                records.append(weapon)

    except FileNotFoundError:
        pass

    return records