
# ------------------------------------------------------------ #
# Title: test_processing_classes.py
# Description: Unit tests for the FileProcessor class
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# ------------------------------------------------------------ #

import unittest
import json
import os
import tempfile

from data_classes import Employee
from processing_classes import FileProcessor


class TestFileProcessor(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_name = os.path.join(
            self.temp_dir.name, "TestEmployeeRatings.json"
        )

        self.employee_data = [
            Employee("John", "Doe", "2030-01-01", 5),
            Employee("Alice", "Smith", "2030-01-01", 4)
        ]

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_write_employee_data_to_file(self):
        result = FileProcessor.write_employee_data_to_file(
            self.file_name, self.employee_data
        )

        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.file_name))

    def test_saved_json_data(self):
        FileProcessor.write_employee_data_to_file(
            self.file_name, self.employee_data
        )

        with open(self.file_name, "r") as file:
            data = json.load(file)

        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["FirstName"], "John")
        self.assertEqual(data[0]["LastName"], "Doe")
        self.assertEqual(data[0]["ReviewDate"], "2030-01-01")
        self.assertEqual(data[0]["ReviewRating"], 5)

    def test_write_empty_employee_data(self):
        FileProcessor.write_employee_data_to_file(
            self.file_name, []
        )

        with open(self.file_name, "r") as file:
            data = json.load(file)

        self.assertEqual(data, [])

    def test_read_employee_data_from_file(self):
        FileProcessor.write_employee_data_to_file(
            self.file_name, self.employee_data
        )

        loaded_data = FileProcessor.read_employee_data_from_file(
            self.file_name, [], Employee
        )

        self.assertEqual(len(loaded_data), 2)
        self.assertIsInstance(loaded_data[0], Employee)

    def test_read_employee_values(self):
        FileProcessor.write_employee_data_to_file(
            self.file_name, self.employee_data
        )

        loaded_data = FileProcessor.read_employee_data_from_file(
            self.file_name, [], Employee
        )

        self.assertEqual(loaded_data[0].first_name, "John")
        self.assertEqual(loaded_data[0].last_name, "Doe")
        self.assertEqual(
            loaded_data[0].review_date.isoformat(), "2030-01-01"
        )
        self.assertEqual(loaded_data[0].review_rating, 5)

    def test_read_empty_employee_data(self):
        FileProcessor.write_employee_data_to_file(
            self.file_name, []
        )

        loaded_data = FileProcessor.read_employee_data_from_file(
            self.file_name, [], Employee
        )

        self.assertEqual(loaded_data, [])


if __name__ == "__main__":
    unittest.main()
