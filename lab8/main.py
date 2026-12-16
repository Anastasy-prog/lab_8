import argparse

from repository import OpenMeteoRepository, WeatherRepositoryError
from service import WeatherService
from view import show_error, show_weather


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Текущая погода по координатам")
    parser.add_argument("--lat", type=float, required=True, help="Широта в градусах")
    parser.add_argument("--lon", type=float, required=True, help="Долгота в градусах")
    args = parser.parse_args(argv)

    service = WeatherService(OpenMeteoRepository())
    try:
        weather = service.current_weather(latitude=args.lat, longitude=args.lon)
    except ValueError as error:
        show_error(str(error))
        return 2
    except WeatherRepositoryError as error:
        show_error(str(error))
        return 1

    show_weather(weather)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
