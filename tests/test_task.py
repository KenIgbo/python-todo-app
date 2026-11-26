import io
import os
import tempfile
import unittest
from unittest.mock import patch
from todo.storage import Task
from todo.task import (
    add_task,
    view_tasks,
    complete_task,
    rename_task,
    delete_task,
)


class TestTask(unittest.TestCase):
    def setUp(self):
        # Isolate every test inside a temporary working directory
        self.orig_dir = os.getcwd()
        self.tmp_dir = tempfile.TemporaryDirectory()
        os.chdir(self.tmp_dir.name)

    def tearDown(self):
        os.chdir(self.orig_dir)
        self.tmp_dir.cleanup()

    # --- add_task tests ---

    @patch("builtins.input", side_effect=["Learn unittest"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_add_task_success(self, mock_stdout, _mock_input):
        tasks_list = []
        add_task(tasks_list)

        self.assertEqual(len(tasks_list), 1)
        self.assertEqual(tasks_list[0].title, "Learn unittest")
        self.assertEqual(tasks_list[0].Id, 1)
        self.assertFalse(tasks_list[0].completed)
        self.assertIn("Task 'Learn unittest' added successfully", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["   "])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_add_task_rejects_empty_title(self, mock_stdout, _mock_input):
        tasks_list = []
        add_task(tasks_list)

        self.assertEqual(tasks_list, [])
        self.assertIn("Task title cannot be empty", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["Existing Task"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_add_task_rejects_duplicate_title(self, mock_stdout, _mock_input):
        tasks_list = [Task("Existing Task", 1, False)]
        add_task(tasks_list)

        self.assertEqual(len(tasks_list), 1)
        self.assertIn("Task with this title already exists", mock_stdout.getvalue())

    # --- view_tasks tests ---

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_view_tasks_empty(self, mock_stdout):
        view_tasks([])
        self.assertIn("No tasks to display", mock_stdout.getvalue())

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_view_tasks_displays_formatted_rows(self, mock_stdout):
        tasks_list = [
            Task("Incomplete Task", 1, False),
            Task("Done Task", 2, True),
        ]
        view_tasks(tasks_list)
        out = mock_stdout.getvalue()

        self.assertIn("Incomplete Task", out)
        self.assertIn("[x]", out)
        self.assertIn("Done Task", out)
        self.assertIn("[✔]", out)

    # --- complete_task tests ---

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_empty_list(self, mock_stdout):
        complete_task([])
        self.assertIn("No tasks to complete", mock_stdout.getvalue())

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_all_already_completed(self, mock_stdout):
        complete_task([Task("Task 1", 1, True)])
        self.assertIn("All tasks completed", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["abc"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_invalid_id(self, mock_stdout, _mock_input):
        complete_task([Task("Task 1", 1, False)])
        self.assertIn("ID must be a number", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["99"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_id_not_found(self, mock_stdout, _mock_input):
        complete_task([Task("Task 1", 1, False)])
        self.assertIn("ID not found", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_already_completed_item(self, mock_stdout, _mock_input):
        tasks_list = [Task("Task 1", 1, True), Task("Task 2", 2, False)]
        complete_task(tasks_list)
        self.assertIn("Task already completed", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_complete_task_success(self, mock_stdout, _mock_input):
        tasks_list = [Task("Task 1", 1, False)]
        complete_task(tasks_list)

        self.assertTrue(tasks_list[0].completed)
        self.assertIn("Task marked completed", mock_stdout.getvalue())

    # --- rename_task tests ---

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_rename_task_empty_list(self, mock_stdout):
        rename_task([])
        self.assertIn("No tasks to rename", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1", "   "])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_rename_task_rejects_empty_new_title(self, mock_stdout, _mock_input):
        tasks_list = [Task("Old Title", 1, False)]
        rename_task(tasks_list)

        self.assertEqual(tasks_list[0].title, "Old Title")
        self.assertIn("Task title cannot be empty", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1", "Old Title"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_rename_task_rejects_identical_title(self, mock_stdout, _mock_input):
        tasks_list = [Task("Old Title", 1, False)]
        rename_task(tasks_list)

        self.assertIn("Cannot rename with this title", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1", "New Title"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_rename_task_success(self, mock_stdout, _mock_input):
        tasks_list = [Task("Old Title", 1, False)]
        rename_task(tasks_list)

        self.assertEqual(tasks_list[0].title, "New Title")
        self.assertIn("Task renamed to 'New Title' successfully", mock_stdout.getvalue())

    # --- delete_task tests ---

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_delete_task_empty_list(self, mock_stdout):
        delete_task([])
        self.assertIn("No tasks to delete!", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["42"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_delete_task_id_not_found(self, mock_stdout, _mock_input):
        delete_task([Task("Task 1", 1, False)])
        self.assertIn("ID not found", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["1"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_delete_task_success(self, mock_stdout, _mock_input):
        tasks_list = [Task("Task 1", 1, False), Task("Task 2", 2, False)]
        delete_task(tasks_list)

        self.assertEqual(len(tasks_list), 1)
        self.assertEqual(tasks_list[0].Id, 2)
        self.assertIn("Task deleted successfully", mock_stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
