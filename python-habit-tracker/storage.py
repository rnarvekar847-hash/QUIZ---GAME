"""JSON file storage for the Habit Tracker application."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("habits.json")


def _validate_habits(habits):
    """Raise ValueError when saved habit data has an unusable structure."""
    if not isinstance(habits, list):
        raise ValueError("The habits file must contain a JSON list.")

    required_fields = {"id", "habit", "created", "completed_dates"}

    for index, habit in enumerate(habits, start=1):
        if not isinstance(habit, dict):
            raise ValueError(f"Habit entry {index} must be a JSON object.")

        missing_fields = required_fields - habit.keys()
        if missing_fields:
            missing = ", ".join(sorted(missing_fields))
            raise ValueError(
                f"Habit entry {index} is missing required field(s): {missing}."
            )

        for field in ("id", "habit", "created"):
            if not isinstance(habit[field], str) or not habit[field].strip():
                raise ValueError(
                    f"Habit entry {index} has an invalid '{field}' value."
                )

        if not isinstance(habit["completed_dates"], list) or not all(
            isinstance(day, str) for day in habit["completed_dates"]
        ):
            raise ValueError(
                f"Habit entry {index} must have a list of completion-date strings."
            )


def load_habits():
    """Load habits from JSON, returning an empty list when no file exists."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            habits = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{DATA_FILE.name} contains invalid JSON. Repair the file before continuing."
        ) from error

    _validate_habits(habits)
    return habits


def save_habits(habits):
    """Validate and safely save habits to the JSON data file."""
    _validate_habits(habits)
    temporary_file = DATA_FILE.with_name(DATA_FILE.name + ".tmp")

    try:
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(habits, file, indent=4, ensure_ascii=False)
            file.write("\n")
        temporary_file.replace(DATA_FILE)
    finally:
        if temporary_file.exists():
            temporary_file.unlink()
