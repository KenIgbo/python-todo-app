import io
import unittest
from unittest.mock import patch
import main


class TestMain(unittest.TestCase):
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_menu_prints_all_options(self, mock_stdout):
        main.menu()
        out = mock_stdout.getvalue()

        expected_items = [
            "1. Add Task",
            "2. View Tasks",
            "3. Complete Task",
            "4. Rename Task",
            "5. Delete Task",
            "6. Exit",
        ]
        for item in expected_items:
            self.assertIn(item, out)

    @patch("sys.stdout", new_callable=io.StringIO)
    @patch("builtins.input", side_effect=["1", "2", "3", "4", "5", "99", "abc", "6"])
    def test_main_routes_options_and_exits(self, _mock_input, mock_stdout):
        called = []

        with (
            patch.object(main, "load_tasks", side_effect=lambda _: called.append("load_tasks")),
            patch.object(main, "add_task", side_effect=lambda _: called.append("add_task")),
            patch.object(main, "view_tasks", side_effect=lambda _: called.append("view_tasks")),
            patch.object(main, "complete_task", side_effect=lambda _: called.append("complete_task")),
            patch.object(main, "rename_task", side_effect=lambda _: called.append("rename_task")),
            patch.object(main, "delete_task", side_effect=lambda _: called.append("delete_task")),
        ):
            with self.assertRaises(SystemExit):
                main.main()

        out = mock_stdout.getvalue()

        self.assertEqual(
            called,
            [
                "load_tasks",
                "add_task",
                "view_tasks",
                "complete_task",
                "rename_task",
                "delete_task",
            ],
        )
        self.assertIn("TODO LIST APP", out)
        self.assertIn("Unknown option! please select a number between 1 and 6", out)
        self.assertIn("Option must be a number between 1 and 6", out)


if __name__ == "__main__":
    unittest.main()