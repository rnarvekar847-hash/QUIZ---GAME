"""Command-line Habit Tracker. Run this file to start the application."""

from datetime import date, datetime, timedelta

from storage import load_habits, save_habits

AVAILABLE_HABITS = [
    "GYM",
    "READING",
    "MEDITATION",
    "JOURNALING",
    "WALKING",
]


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 40)
    print("       WELCOME TO HABIT TRACKER")
    print("=" * 40)
    print("1. Add Habit")
    print("2. View Habits")
    print("3. Complete Habit")
    print("4. View History")
    print("5. View Streak")
    print("6. Delete Habit")
    print("7. Exit")
    print("=" * 40)


def add_habit(habits):
    """Add one habit from the available list."""
    print("\nAvailable habits:")
    print(", ".join(AVAILABLE_HABITS))

    selected_habit = input("Choose a habit: ").strip().upper()

    if selected_habit not in AVAILABLE_HABITS:
        print("Invalid habit. Choose one from the list.")
        return

    if any(habit["habit"] == selected_habit for habit in habits):
        print("You have already added this habit.")
        return

    now = datetime.now()
    new_habit = {
        # Microseconds reduce the chance of creating duplicate IDs.
        "id": now.strftime("%Y%m%d%H%M%S%f"),
        "habit": selected_habit,
        "created": now.strftime("%Y-%m-%d"),
        "completed_dates": [],
    }

    habits.append(new_habit)
    save_habits(habits)
    print(f"\n{selected_habit} added successfully!")
    print("ID:", new_habit["id"])


def view_habits(habits):
    """Display all saved habits."""
    if not habits:
        print("You have not added any habits yet.")
        return

    print("\nYour habits:")
    for habit in habits:
        print("-" * 40)
        print("ID:", habit["id"])
        print("Habit:", habit["habit"])
        print("Created:", habit["created"])
    print("-" * 40)


def complete_habit(habits):
    """Record today's completion for a selected habit."""
    if not habits:
        print("You have not added any habits yet.")
        return

    print("\nYour habits:")
    for habit in habits:
        print(habit["id"], "-", habit["habit"])

    habit_id = input("Enter the ID of the habit you completed: ").strip()

    for habit in habits:
        if habit["id"] == habit_id:
            today_string = date.today().isoformat()

            if today_string in habit["completed_dates"]:
                print("You have already completed this habit today.")
            else:
                habit["completed_dates"].append(today_string)
                save_habits(habits)
                print(f"{habit['habit']} completed successfully!")
            return

    print("Habit ID not found.")


def view_history(habits):
    """Show the completion dates for every habit."""
    if not habits:
        print("You have not added any habits yet.")
        return

    for habit in habits:
        print("\n" + "-" * 40)
        print("Habit:", habit["habit"])

        if not habit["completed_dates"]:
            print("No completion history yet.")
        else:
            print("Completed on:")
            for completed_day in sorted(habit["completed_dates"]):
                print("✓", completed_day)


def calculate_current_streak(completed_dates):
    """Calculate a streak that is active today or was active yesterday.

    If the user has not completed the habit today yet, yesterday can still
    anchor the current streak. Missing both today and yesterday means zero.
    """
    completed_days = {
        datetime.strptime(day, "%Y-%m-%d").date()
        for day in completed_dates
    }

    today = date.today()
    yesterday = today - timedelta(days=1)

    if today in completed_days:
        current_day = today
    elif yesterday in completed_days:
        current_day = yesterday
    else:
        return 0

    streak = 0
    while current_day in completed_days:
        streak += 1
        current_day -= timedelta(days=1)

    return streak


def view_streaks(habits):
    """Display the current streak for every habit."""
    if not habits:
        print("You have not added any habits yet.")
        return

    for habit in habits:
        try:
            streak = calculate_current_streak(habit["completed_dates"])
        except (TypeError, ValueError):
            print(f"{habit['habit']}: invalid completion date in saved data")
            continue

        print(f"{habit['habit']}: {streak} day streak")


def delete_habit(habits):
    """Delete a habit after asking for confirmation."""
    if not habits:
        print("You have not added any habits yet.")
        return

    print("\nYour habits:")
    for habit in habits:
        print(habit["id"], "-", habit["habit"])

    habit_id = input("Enter the ID of the habit you want to delete: ").strip()

    for habit in habits:
        if habit["id"] == habit_id:
            confirmation = input(
                f"Delete {habit['habit']}? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                habits.remove(habit)
                save_habits(habits)
                print("Habit deleted successfully.")
            else:
                print("Deletion cancelled.")
            return

    print("Habit ID not found.")


def main():
    """Load saved data and run the menu until the user exits."""
    try:
        habits = load_habits()
    except ValueError as error:
        print("Could not load your habits:", error)
        return

    print("Welcome! Your saved habits have been loaded.")

    while True:
        show_menu()

        try:
            choice = int(input("Please select an option (1-7): "))
        except ValueError:
            print("Please enter a number from 1 to 7.")
            continue

        if choice == 1:
            add_habit(habits)
        elif choice == 2:
            view_habits(habits)
        elif choice == 3:
            complete_habit(habits)
        elif choice == 4:
            view_history(habits)
        elif choice == 5:
            view_streaks(habits)
        elif choice == 6:
            delete_habit(habits)
        elif choice == 7:
            print("Thank you for using Habit Tracker!")
            break
        else:
            print("Invalid option. Please select a number from 1 to 7.")


if __name__ == "__main__":
    main()
