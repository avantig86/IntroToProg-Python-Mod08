# -------------------------------------------------- #
# Title: test_presentation_classes.py
# Description: Unit tests for the IO class
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# -------------------------------------------------- #

import unittest
from unittest.mock import patch
from io import StringIO

from data_classes import Employee
from presentation_classes import IO


class TestIO(unittest.TestCase):
    """Test the presentation layer of the application."""

    def test_output_menu(self):
        """Test displaying the menu."""
        with patch("sys.stdout", new_callable=StringIO) as output:
            IO.output_menu("Employee Ratings")
            self.assertIn("Employee Ratings", output.getvalue())

    def test_valid_menu_choice(self):
        """Test valid menu selections."""
        for choice in ("1", "2", "3", "4"):
            with patch("builtins.input", return_value=choice):
                self.assertEqual(IO.input_menu_choice(), choice)

    def test_invalid_menu_choice(self):
        """Test an invalid menu selection."""
        with patch("builtins.input", return_value="9"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                IO.input_menu_choice()
                self.assertIn("Invalid menu choice", output.getvalue())

    def test_output_error_messages(self):
        """Test displaying error messages."""
        with patch("sys.stdout", new_callable=StringIO) as output:
            IO.output_error_messages(
                "Test error", ValueError("Invalid value")
            )
            self.assertIn("Test error", output.getvalue())
            self.assertIn("Invalid value", output.getvalue())

    def test_output_employee_data(self):
        """Test displaying employee ratings."""
        employees = [Employee("John", "Doe", "2026-12-02", 5)]

        with patch("sys.stdout", new_callable=StringIO) as output:
            IO.output_employee_data(employees)
            self.assertIn("John Doe", output.getvalue())
            self.assertIn("Leading", output.getvalue())

    def test_valid_employee_input(self):
        """Test adding a valid employee record."""
        employees = []

        with patch("builtins.input", side_effect=[
            "John", "Doe", "2026-12-02", "5"
        ]):
            with patch("sys.stdout", new_callable=StringIO):
                IO.input_employee_data(employees, Employee)

        self.assertEqual(len(employees), 1)
        self.assertEqual(employees[0].first_name, "John")
        self.assertEqual(employees[0].review_rating, 5)

    def test_invalid_employee_name(self):
        """Test rejecting an invalid employee name."""
        employees = []

        with patch("builtins.input", return_value="John123"):
            with patch("sys.stdout", new_callable=StringIO):
                IO.input_employee_data(employees, Employee)

        self.assertEqual(len(employees), 0)

    def test_invalid_employee_date(self):
        """Test rejecting an invalid review date."""
        employees = []

        with patch("builtins.input", side_effect=[
            "John", "Doe", "2026-13-45", "5"
        ]):
            with patch("sys.stdout", new_callable=StringIO):
                IO.input_employee_data(employees, Employee)

        self.assertEqual(len(employees), 0)

    def test_invalid_employee_rating(self):
        """Test rejecting an invalid review rating."""
        employees = []

        with patch("builtins.input", side_effect=[
            "John", "Doe", "2026-12-02", "8"
        ]):
            with patch("sys.stdout", new_callable=StringIO):
                IO.input_employee_data(employees, Employee)

        self.assertEqual(len(employees), 0)


if __name__ == "__main__":
    unittest.main()