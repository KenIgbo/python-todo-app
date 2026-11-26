import os
import tempfile
import unittest
from todo.storage import Task, update_next_ID, save_task, load_tasks


class TestStorage(unittest.TestCase):
    def test_update_next_id(self):
        cases = [
            ([], 1),
            ([Task("Task 1", 1, False), Task("Task 2", 2, True)], 3),
            ([Task("Task 5", 5, False), Task("Task 2", 2, False), Task("Task 9", 9, True)], 10),
        ]
        for tasks_list, expected_id in cases:
            with self.subTest(expected_id=expected_id):
                self.assertEqual(update_next_ID(tasks_list), expected_id)

    def test_save_and_load_tasks_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            test_file = os.path.join(tmp_dir, "tasks.json")
            original_tasks = [
                Task("Buy milk", 1, False),
                Task("Write unittest suite", 2, True),
            ]

            save_task(original_tasks, file_name=test_file)

            loaded_tasks = []
            load_tasks(loaded_tasks, file_name=test_file)

            self.assertEqual(len(loaded_tasks), 2)
            self.assertEqual(loaded_tasks[0].title, "Buy milk")
            self.assertEqual(loaded_tasks[0].Id, 1)
            self.assertFalse(loaded_tasks[0].completed)
            self.assertEqual(loaded_tasks[1].title, "Write unittest suite")
            self.assertEqual(loaded_tasks[1].Id, 2)
            self.assertTrue(loaded_tasks[1].completed)

    def test_load_tasks_missing_file_clears_list(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            missing_file = os.path.join(tmp_dir, "does_not_exist.json")
            existing_tasks = [Task("Existing", 1, False)]

            load_tasks(existing_tasks, file_name=missing_file)

            self.assertEqual(existing_tasks, [])

    def test_load_tasks_corrupted_json_clears_list(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            bad_file = os.path.join(tmp_dir, "corrupted.json")
            with open(bad_file, "w") as f:
                f.write("{invalid json")

            existing_tasks = [Task("Existing", 1, False)]
            load_tasks(existing_tasks, file_name=bad_file)

            self.assertEqual(existing_tasks, [])


if __name__ == "__main__":
    unittest.main()
