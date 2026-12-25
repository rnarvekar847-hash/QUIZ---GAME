""""Automated tests for the Habit Tracker storage and streak logic."""

import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

import main
import storage


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "habits.json"
        self.file_patch = patch.object(storage, "DATA_FILE", self.data_file)
        self.file_patch.start()
        self.addCleanup(self.file_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)

    def test_missing_file_returns_empty_list(self):
        self.assertEqual(storage.load_habits(), [])

    def test_save_and_load_round_trip(self):
        habits = [
            {
                "id": "test-1",
                "habit": "READING",
                "created": "2026-01-01",
                "completed_dates": ["2026-01-01"],
            }
        ]
        storage.save_habits(habits)
        self.assertEqual(storage.load_habits(), habits)

    def test_invalid_json_raises_clear_error(self):
        self.data_file.write_text("{not valid JSON", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "invalid JSON"):
            storage.load_habits()

    def test_non_list_json_is_rejected(self):
        self.data_file.write_text('{"habit": "READING"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "JSON list"):
            storage.load_habits()

    def test_invalid_habit_record_is_rejected(self):
        self.data_file.write_text('[{"habit": "READING"}]', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing required field"):
            storage.load_habits()


class StreakTests(unittest.TestCase):
    def test_counts_consecutive_days_through_today(self):
        today = date.today()
        completed = [
            (today - timedelta(days=offset)).isoformat()
            for offset in range(4)
        ]
        self.assertEqual(main.calculate_current_streak(completed), 4)

    def test_yesterday_can_anchor_active_streak(self):
        yesterday = date.today() - timedelta(days=1)
        completed = [
            (yesterday - timedelta(days=offset)).isoformat()
            for offset in range(3)
        ]
        self.assertEqual(main.calculate_current_streak(completed), 3)

    def test_old_streak_is_not_current(self):
        old_date = date.today() - timedelta(days=4)
        self.assertEqual(main.calculate_current_streak([old_date.isoformat()]), 0)

    def test_invalid_completion_date_raises_value_error(self):
        with self.assertRaises(ValueError):
            main.calculate_current_streak(["not-a-date"])


class HabitActionTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "habits.json"
        self.file_patch = patch.object(storage, "DATA_FILE", self.data_file)
        self.file_patch.start()
        self.addCleanup(self.file_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)

    def test_add_complete_and_delete_persist_changes(self):
        habits = []
        with patch("builtins.input", return_value="GYM"):
            main.add_habit(habits)

        self.assertEqual(len(storage.load_habits()), 1)
        habit_id = habits[0]["id"]

        with patch("builtins.input", return_value=habit_id):
            main.complete_habit(habits)

        saved_habits = storage.load_habits()
        self.assertEqual(
            saved_habits[0]["completed_dates"], [date.today().isoformat()]
        )

        with patch("builtins.input", side_effect=[habit_id, "yes"]):
            main.delete_habit(habits)

        self.assertEqual(storage.load_habits(), [])

    def test_add_habit_saves_new_habit(self):
        habits = []
        with patch("builtins.input", return_value="gym"), patch.object(
            main, "save_habits"
        ) as save_mock:
            main.add_habit(habits)

        self.assertEqual(len(habits), 1)
        self.assertEqual(habits[0]["habit"], "GYM")
        self.assertEqual(habits[0]["completed_dates"], [])
        save_mock.assert_called_once_with(habits)

    def test_duplicate_habit_is_not_added(self):
        habits = [
            {
                "id": "existing",
                "habit": "GYM",
                "created": date.today().isoformat(),
                "completed_dates": [],
            }
        ]
        with patch("builtins.input", return_value="GYM"), patch.object(
            main, "save_habits"
        ) as save_mock:
            main.add_habit(habits)

        self.assertEqual(len(habits), 1)
        save_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
