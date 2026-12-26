class EmployeeNotFoundError(KeyError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} was not found")

class EmployeeAlreadyExistsError(ValueError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} already exists")

class InvalidAgeError(ValueError):
    def __init__(
        self,
        age: int,
        min_age: int = 18,
        max_age: int = 75,
    ) -> None:
        super().__init__(
            f"Age ({age}) should be not less than {min_age} "
            f"and not greater than {max_age}"
        )
