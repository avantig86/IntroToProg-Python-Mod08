
# --------------------------------------------------------- #
# Title: data_classes.py
# Description: Classes for managing employee data
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# --------------------------------------------------------- #

from datetime import date


class Person:
    """A class representing a person's first and last name."""

    def __init__(self, first_name: str = "", last_name: str = ""):
        """Initialize the person's name."""
        self.first_name = first_name
        self.last_name = last_name

    @property
    def first_name(self):
        """Return the formatted first name."""
        return self.__first_name.title()

    @first_name.setter
    def first_name(self, value: str):
        """Validate and assign the first name."""
        if value.isalpha() or value == "":
            self.__first_name = value
        else:
            raise ValueError("The first name should contain only letters.")

    @property
    def last_name(self):
        """Return the formatted last name."""
        return self.__last_name.title()

    @last_name.setter
    def last_name(self, value: str):
        """Validate and assign the last name."""
        if value.isalpha() or value == "":
            self.__last_name = value
        else:
            raise ValueError("The last name should contain only letters.")

    def __str__(self):
        """Return comma-separated person data."""
        return f"{self.first_name},{self.last_name}"


class Employee(Person):
    """A class representing employee performance review data."""

    def __init__(self, first_name: str = "",
                 last_name: str = "",
                 review_date: str = "1900-01-01",
                 review_rating: int = 3):
        """Initialize employee information and review data."""
        super().__init__(first_name, last_name)
        self.review_date = review_date
        self.review_rating = review_rating

    @property
    def review_date(self):
        """Return the employee's review date."""
        return self.__review_date

    @review_date.setter
    def review_date(self, value: str):
        """Validate and assign the review date."""
        parsed_date = date.fromisoformat(value)
        if parsed_date.isoformat() != value:
            raise ValueError("Date format must be YYYY-MM-DD.")
        self.__review_date = parsed_date

    @property
    def review_rating(self):
        """Return the employee's review rating."""
        return self.__review_rating

    @review_rating.setter
    def review_rating(self, value: int):
        """Validate and assign a rating between 1 and 5."""
        if type(value) is int and value in (1, 2, 3, 4, 5):
            self.__review_rating = value
        else:
            raise ValueError("Please choose only values 1 through 5.")

    def __str__(self):
        """Return comma-separated employee review data."""
        return (f"{self.first_name},{self.last_name},"
                f"{self.review_date},{self.review_rating}")
