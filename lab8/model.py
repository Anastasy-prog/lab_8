from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Coordinates:
    latitude: float
    longitude: float

    def __post_init__(self) -> None:
        if not -90 <= self.latitude <= 90:
            raise ValueError("Широта должна быть от −90 до 90 градусов.")
        if not -180 <= self.longitude <= 180:
            raise ValueError("Долгота должна быть от −180 до 180 градусов.")


@dataclass(frozen=True)
class CurrentWeather:
    time_utc: datetime
    temperature_c: float
    wind_speed_kmh: float
