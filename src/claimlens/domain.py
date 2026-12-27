from abc import ABC, abstractmethod
from dataclasses import dataclass, field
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


@dataclass(frozen=True)
class DamagePhoto:
    filename: str
    checksum: str


@dataclass
class Claim(ABC):
    number: str
    policy: Policy
    incident_date: date
    photos: list[DamagePhoto] = field(default_factory=list)

    def add_photo(self, photo: DamagePhoto) -> None:
        if any(p.checksum == photo.checksum for p in self.photos):
            raise ValueError(f"Duplicate photo: {photo.filename}")
        self.photos.append(photo)

    def is_covered(self) -> bool:
        return self.policy.covers(self.incident_date)

    @abstractmethod
    def required_documents(self) -> list[str]:
        """Documents this type of claim needs"""

    def missing_documents(self, submitted: set[str]) -> list[str]:
        return [d for d in self.required_documents() if d not in submitted]


class AccidentClaim(Claim):
    def required_documents(self) -> list[str]:
        return ["photos", "repair_estimate"]


class TheftClaim(Claim):
    def required_documents(self) -> list[str]:
        return ["fir", "rc_book"]


class FloodClaim(Claim):
    def required_documents(self) -> list[str]:
        return ["photos", "weather_report"]
