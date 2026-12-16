from model import Coordinates, CurrentWeather
from repository import WeatherRepository


class WeatherService:
    def __init__(self, repository: WeatherRepository) -> None:
        self.repository = repository

    def current_weather(self, latitude: float, longitude: float) -> CurrentWeather:
        coordinates = Coordinates(latitude=latitude, longitude=longitude)
        return self.repository.get_current(coordinates)
