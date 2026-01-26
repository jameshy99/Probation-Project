from dataclasses import dataclass
from datetime import date

@dataclass
class Offender:
    name: str
    address: str
    gender: str
    prisonerId: str
    releaseDate: date
    licence_end_date: date
    notes: str
    current_prison: str
    category: str
    hasPhoto: bool


