from HW18.src.Employee import Employee
from HW18.src.custom_exceptions import EmployeeAlreadyExistsError, EmployeeNotFoundError

class Company:
    #TODO
    #Introduce the fields required for implementation of below methods
    #Feel free to introduce any additional helper methods if needed in the class with double underscore prefix (__) as private
    #all method implementations should be as much as possible optimized
    #Feel free to introduce additional fields and functionality providing best performance
    #All field names should have dubble uderscore prefix (__) for designating private access
    def __init__(self) -> None:
        self.__employees: dict[int, Employee] = {}
        self.__departments: dict[str, list[Employee]] = {}
        self.__salary_budget: int = 0

    def add_employee(self, empl: Employee) -> None:
        """
        adds new Employee object
        in the case an Employee with empl.id already exists
         it raises Exception EmployeeAlreadyExistsError
        """
        if empl.id in self.__employees:
            raise EmployeeAlreadyExistsError(empl.id)
        self.__employees[empl.id] = empl
        self.__departments.setdefault(empl.department, []).append(empl)
        self.__salary_budget += empl.salary

    def get_employee(self, id: int) -> Employee | None:
        """
        returns employee by a given ID
        If such employee doesn't exists it returns None
        """
        return self.__employees.get(id)

    def remove_employee(self, id: int) -> Employee:
        """
        removes employee by a given ID
        If an employee with a given ID doesn't exist, it raises EmployeeNotFoundError
        """
        employee = self.__employees.pop(id, None)
        if employee is None:
            raise EmployeeNotFoundError(id)

        department_employees = self.__departments[employee.department]
        department_employees.remove(employee)
        if not department_employees:
            del self.__departments[employee.department]
        self.__salary_budget -= employee.salary
        return employee

    def get_all_employees(self) -> list[Employee]:
        """
        returns list of all employees
        If none exists it returns empty list
        """
        return list(self.__employees.values())

    def get_employees_department(self, dep: str) -> list[Employee]:
        """
        returns list of employees working in a given department
        """
        return list(self.__departments.get(dep, []))

    def get_departments(self) -> list[str]:
        """
        returns list of departments in which at least one employee works
        """
        return list(self.__departments)

    def salary_budget(self) -> int:
        """
        returns total salary of all employees
        """
        return self.__salary_budget
