
# --------------------------------------------------------- #
# Title: main.py
# Description: Employee performance review application
# ChangeLog: (Who, When, What)
# Avanti Gulhane, 12/02/2026, Assignment 08
# --------------------------------------------------------- #

from data_classes import Employee
from processing_classes import FileProcessor
from presentation_classes import IO


# Constants
FILE_NAME: str = "EmployeeRatings.json"

MENU: str = '''
---- Employee Ratings ------------------------------
  Select from the following menu:
    1. Show current employee rating data.
    2. Enter new employee rating data.
    3. Save data to a file.
    4. Exit the program.
--------------------------------------------------
'''


def main():
    """Run the employee performance review application."""

    # Variables
    employees: list = []
    menu_choice = ""

    # Load existing employee records
    employees = FileProcessor.read_employee_data_from_file(
        file_name=FILE_NAME,
        employee_data=employees,
        employee_type=Employee
    )

    # Display the menu until the user exits
    while True:

        IO.output_menu(menu=MENU)
        menu_choice = IO.input_menu_choice()

        # Display current employee data
        if menu_choice == "1":
            IO.output_employee_data(
                employee_data=employees)

        # Enter new employee data
        elif menu_choice == "2":
            employees = IO.input_employee_data(
                employee_data=employees,
                employee_type=Employee
            )

            IO.output_employee_data(
                employee_data=employees)

        # Save employee data
        elif menu_choice == "3":
            if FileProcessor.write_employee_data_to_file(
                file_name=FILE_NAME,
                employee_data=employees
            ):
                print(f"Data was saved to the {FILE_NAME} file.")

        # Exit the application
        elif menu_choice == "4":
            print("Thank you for using the Employee Ratings application!")
            break


if __name__ == "__main__":
    main()
