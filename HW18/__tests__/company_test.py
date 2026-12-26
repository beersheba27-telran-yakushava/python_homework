from datetime import date, timedelta
import pytest
from HW18.src.Company import Company
from HW18.src.Employee import Employee
from HW18.src.custom_exceptions import (
    EmployeeAlreadyExistsError,
    EmployeeNotFoundError,
)

def make_employee(
    employee_id: int,
    department: str = "Engineering",
    salary: int = 5000,
) -> Employee:
    return Employee(
        id=employee_id,
        name=f"Employee {employee_id}",
        birthdate=date.today() - timedelta(days=30 * 365),
        department=department,
        salary=salary,
    )

def test_add_employee_and_reject_duplicate_id() -> None:
    company = Company()
    employee = make_employee(1, salary=5000)

    company.add_employee(employee)

    assert company.get_employee(1) is employee
    assert company.salary_budget() == 5000

    with pytest.raises(EmployeeAlreadyExistsError):
        company.add_employee(make_employee(1, department="Support", salary=9000))

    assert company.get_all_employees() == [employee]
    assert company.get_departments() == ["Engineering"]
    assert company.salary_budget() == 5000

def test_get_employee_returns_none_for_unknown_id() -> None:
    company = Company()
    employee = make_employee(1)
    company.add_employee(employee)

    assert company.get_employee(1) is employee
    assert company.get_employee(2) is None

def test_remove_employee_updates_department_and_salary_budget() -> None:
    company = Company()
    first = make_employee(1, "Engineering", 5000)
    second = make_employee(2, "Engineering", 6000)
    third = make_employee(3, "Support", 4000)
    for employee in (first, second, third):
        company.add_employee(employee)

    assert company.remove_employee(1) is first
    assert company.get_employee(1) is None
    assert company.get_employees_department("Engineering") == [second]
    assert company.salary_budget() == 10000

    assert company.remove_employee(3) is third
    assert company.get_departments() == ["Engineering"]
    assert company.salary_budget() == 6000

def test_remove_employee_raises_for_unknown_id() -> None:
    with pytest.raises(EmployeeNotFoundError):
        Company().remove_employee(999)

def test_get_all_employees_returns_empty_or_all_employees() -> None:
    company = Company()
    assert company.get_all_employees() == []

    employees = [make_employee(1), make_employee(2, "Support")]
    for employee in employees:
        company.add_employee(employee)

    assert company.get_all_employees() == employees

def test_get_employees_department_filters_and_handles_unknown_department() -> None:
    company = Company()
    engineering = [make_employee(1), make_employee(2)]
    support = make_employee(3, "Support")
    for employee in (*engineering, support):
        company.add_employee(employee)

    assert company.get_employees_department("Engineering") == engineering
    assert company.get_employees_department("Support") == [support]
    assert company.get_employees_department("Sales") == []

def test_get_departments_returns_unique_active_departments() -> None:
    company = Company()
    company.add_employee(make_employee(1, "Engineering"))
    company.add_employee(make_employee(2, "Engineering"))
    company.add_employee(make_employee(3, "Support"))

    assert company.get_departments() == ["Engineering", "Support"]

    company.remove_employee(1)
    assert company.get_departments() == ["Engineering", "Support"]
    company.remove_employee(2)
    assert company.get_departments() == ["Support"]

def test_salary_budget_tracks_additions_and_removals() -> None:
    company = Company()
    assert company.salary_budget() == 0

    company.add_employee(make_employee(1, salary=2500))
    company.add_employee(make_employee(2, salary=3500))
    assert company.salary_budget() == 6000

    company.remove_employee(1)
    assert company.salary_budget() == 3500
