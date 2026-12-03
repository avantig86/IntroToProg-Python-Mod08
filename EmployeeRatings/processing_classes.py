
# --------------------------------------------------------- #
# Title: processing_classes.py
# Description: Functions for reading and writing JSON data
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# --------------------------------------------------------- #

import json
from presentation_classes import IO


class FileProcessor:
    """A class for processing employee data in JSON files."""

    @staticmethod
    def read_employee_data_from_file(file_name: str,
                                     employee_data: list,
                                     employee_type: object):
        """Read employee records from a JSON file."""

        try:
            with open(file_name, "r") as file:
                list_of_dictionary_data = json.load(file)

                for employee in list_of_dictionary_data:
                    employee_object = employee_type()

                    employee_object.first_name = employee["FirstName"]
                    employee_object.last_name = employee["LastName"]
                    employee_object.review_date = employee["ReviewDate"]
                    employee_object.review_rating = employee["ReviewRating"]

                    employee_data.append(employee_object)

        except FileNotFoundError as e:
            IO.output_error_messages(
                "The employee data file could not be found.", e)

        except Exception as e:
            IO.output_error_messages(
                "An error occurred while reading employee data.", e)

        return employee_data

    @staticmethod
    def write_employee_data_to_file(file_name: str,
                                    employee_data: list):
        """Write employee records to a JSON file."""

        try:
            list_of_dictionary_data = []

            for employee in employee_data:
                employee_json = {
                    "FirstName": employee.first_name,
                    "LastName": employee.last_name,
                    "ReviewDate": employee.review_date.isoformat(),
                    "ReviewRating": employee.review_rating
                }

                list_of_dictionary_data.append(employee_json)

            with open(file_name, "w") as file:
                json.dump(list_of_dictionary_data, file, indent=2)

            return True

        except PermissionError as e:
            IO.output_error_messages(
                "Please check the file's read/write permissions.", e)

        except TypeError as e:
            IO.output_error_messages(
                "Please check that the data is in valid JSON format.", e)

        except Exception as e:
            IO.output_error_messages(
                "An error occurred while saving employee data.", e)

        return False
