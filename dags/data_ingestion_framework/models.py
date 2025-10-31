from dataclasses import dataclass


@dataclass
class EmployeeRecord:
    id: int
    name: str
    department: str
    salary: float

    @classmethod
    def from_dict(cls, data: dict) -> "EmployeeRecord":
        try:
            return cls(
                id = int(data["id"]),
                name = str(data["name"]),
                department= str(data["department"]),
                salary= float(data["salary"])
            )
        except (KeyError, ValueError, TypeError) as error :
            raise ValueError("Invalid data for EmployeeRecord") from error
