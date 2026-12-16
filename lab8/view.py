import sys

from model import CurrentWeather


def show_weather(weather: CurrentWeather) -> None:
    print(f"Время (UTC): {weather.time_utc:%Y-%m-%d %H:%M}")
    print(f"Температура: {weather.temperature_c:.1f} °C")
    print(f"Скорость ветра: {weather.wind_speed_kmh:.1f} км/ч")


def show_error(message: str) -> None:
    print(f"Ошибка: {message}", file=sys.stderr)
