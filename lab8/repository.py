from datetime import datetime
from math import isfinite
from typing import Protocol

import requests

from model import Coordinates, CurrentWeather


class WeatherRepositoryError(Exception):
    """Данные о погоде не удалось получить или прочитать."""


class WeatherRepository(Protocol):
    def get_current(self, coordinates: Coordinates) -> CurrentWeather:
        """Возвращает текущую погоду для заданных координат."""
        ...


class OpenMeteoRepository:
    URL = "https://api.open-meteo.com/v1/forecast"

    def get_current(self, coordinates: Coordinates) -> CurrentWeather:
        params = {
            "latitude": coordinates.latitude,
            "longitude": coordinates.longitude,
            "current": "temperature_2m,wind_speed_10m",
            "temperature_unit": "celsius",
            "wind_speed_unit": "kmh",
            "timezone": "GMT",
        }
        try:
            response = requests.get(self.URL, params=params, timeout=10)
            response.raise_for_status()
        except requests.RequestException as error:
            raise WeatherRepositoryError("Не удалось получить данные от Open-Meteo.") from error

        try:
            current = response.json()["current"]
            temperature = float(current["temperature_2m"])
            wind_speed = float(current["wind_speed_10m"])
            if not (isfinite(temperature) and isfinite(wind_speed) and wind_speed >= 0):
                raise ValueError("Некорректные значения температуры или скорости ветра.")
            return CurrentWeather(
                time_utc=datetime.fromisoformat(current["time"]),
                temperature_c=temperature,
                wind_speed_kmh=wind_speed,
            )
        except (KeyError, TypeError, ValueError, OverflowError) as error:
            raise WeatherRepositoryError("Open-Meteo вернул неполные или некорректные данные.") from error
