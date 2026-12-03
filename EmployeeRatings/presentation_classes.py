
# --------------------------------------------------------- #
# Title: presentation_classes.py
# Description: Functions for managing user input and output
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# --------------------------------------------------------- #


class IO:
    """A class for managing user input and output."""

    @staticmethod
    def output_error_messages(message: str,
                              error: Exception = None):
        """Display error messages to the user."""
        print(message)

        if error is not None:
            print("-- Technical Error Message --")
            print(error)

    @staticmethod
    def output_menu(menu: str):
        """Display the application menu."""
        print()
        print(menu)
        print()

    @staticmethod
    def input_menu_choice():
        """Collect and validate the user's menu choice."""
        try:
            choice = input("Enter your menu choice number: ")

            if choice not in ("1", "2", "3", "4"):
                raise ValueError(
                    "Please choose only 1, 2, 3, or 4.")

            return choice

        except Exception as e:
            IO.output_error_messages("Invalid menu choice.", e)
            return "0"

    @staticmethod
    def output_employee_data(employee_data: list):
        """Display employee names, review dates, and ratings."""

        rating_descriptions = {
            5: "Leading",
            4: "Strong",
            3: "Solid",
            2: "Building",
            1: "Not Meeting Expectations"
        }

        print()
        print("-" * 50)

        for employee in employee_data:
            description = rating_descriptions[
                employee.review_rating]

            print(
                f"{employee.first_name} "
                f"{employee.last_name} is rated as "
                f"{employee.review_rating} ({description}) "
                f"on {employee.review_date}"
            )

        print("-" * 50)
        print()

    @staticmethod
    def input_employee_data(employee_data: list,
                            employee_type: object):
        """Collect and validate a new employee review."""

        try:
            employee_object = employee_type()

            first_name = input(
                "What is the employee's first name? ").strip()

            if not first_name:
                raise ValueError("First name cannot be empty.")

            employee_object.first_name = first_name

            last_name = input(
                "What is the employee's last name? ").strip()

            if not last_name:
                raise ValueError("Last name cannot be empty.")

            employee_object.last_name = last_name

            employee_object.review_date = input(
                "What is their review date (YYYY-MM-DD)? ")

            employee_object.review_rating = int(input(
                "What is their review rating (1-5)? "))

            employee_data.append(employee_object)

            print("Employee review successfully added.")

        except ValueError as e:
            IO.output_error_messages("Invalid employee data.", e)

        except Exception as e:
            IO.output_error_messages(
                "An unexpected error occurred.", e)

        return employee_data
