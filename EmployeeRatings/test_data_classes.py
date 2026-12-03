
# ---------------------------------------------------------- #
# Title: test_data_classes.py
# Description: Unit tests for Person and Employee classes
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# ---------------------------------------------------------- #

import unittest
from datetime import date
from data_classes import Person, Employee


class TestPerson(unittest.TestCase):
    """Unit tests for the Person class."""

    def test_person_creation(self):
        person = Person("john", "doe")
        self.assertEqual(person.first_name, "John")
        self.assertEqual(person.last_name, "Doe")

    def test_invalid_first_name(self):
        with self.assertRaises(ValueError):
            Person("John123", "Doe")

    def test_invalid_last_name(self):
        with self.assertRaises(ValueError):
            Person("John", "Doe123")

    def test_person_string(self):
        person = Person("John", "Doe")
        self.assertEqual(str(person), "John,Doe")


class TestEmployee(unittest.TestCase):
    """Unit tests for the Employee class."""

    def test_employee_creation(self):
        employee = Employee("John", "Doe", "2030-01-01", 5)
        self.assertEqual(employee.first_name, "John")
        self.assertEqual(employee.last_name, "Doe")
        self.assertEqual(employee.review_date, date(2030, 1, 1))
        self.assertEqual(employee.review_rating, 5)

    def test_employee_inheritance(self):
        employee = Employee()
        self.assertIsInstance(employee, Person)

    def test_invalid_review_date(self):
        with self.assertRaises(ValueError):
            Employee("John", "Doe", "2026-13-45", 5)

    def test_invalid_review_rating(self):
        with self.assertRaises(ValueError):
            Employee("John", "Doe", "2030-01-01", 8)

    def test_employee_string(self):
        employee = Employee("John", "Doe", "2030-01-01", 5)
        self.assertEqual(str(employee), "John,Doe,2030-01-01,5")


if __name__ == "__main__":
    unittest.main()
