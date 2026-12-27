from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Vehicle:
    registration: str
    make: str
    year: int


@dataclass(frozen=True)
class Policy:
    number: str
    vehicle: Vehicle
    start: date
    end: date

    def covers(self, day: date) -> bool:
        return self.start <= day <= self.end
