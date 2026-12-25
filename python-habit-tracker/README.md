# Python Habit Tracker

A command-line habit tracker built with Python. Add habits, mark them complete, review completion history, calculate active streaks, and save your progress locally in a JSON file.

## Features

- Add predefined habits: Gym, Reading, Meditation, Journaling, and Walking.
- View all saved habits.
- Mark a habit complete once per day.
- View completion history.
- Calculate current streaks (today or yesterday can anchor an active streak).
- Delete a habit with confirmation.
- Save and load data with JSON.
- Validate saved data and report malformed JSON clearly.

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Run the application

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On Windows, `py main.py` also works when the Python launcher is installed.

The application creates `habits.json` automatically when you first save a habit. Your personal `habits.json` file is excluded from Git by `.gitignore` so that private tracking data is not accidentally published.

## Run the tests

From the project folder, run:

```bash
python -m unittest discover -s tests -v
```

The tests use Python's built-in `unittest` module; no test framework needs to be installed.

## Project structure

```text
python-habit-tracker/
├── main.py                 # Menu and habit-tracking features
├── storage.py              # JSON loading, validation, and saving
├── habits.json.example     # Empty example data file
├── tests/
│   └── test_habit_tracker.py
├── .gitignore
└── README.md
```

## What I practised

Python functions, lists, dictionaries, loops, conditionals, input validation, date and time handling, file handling, JSON, exception handling, and splitting a program into multiple modules.

## Possible future improvements

- Allow custom habit names.
- Add weekly and monthly summaries.
- Add a graphical interface.

---

Built as a Python learning project.
