import math

from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path


DIR = Path(__file__).parent


@dataclass
class TemperatureData:
    datetime: datetime
    value_in_kelvin: float

    @staticmethod
    def from_csv(csv: str) -> "TemperatureData":
        dt, kelvin = csv.split(",")
        return TemperatureData(datetime.fromisoformat(dt), float(kelvin))


def write_celsius_values_in_timeframe_to_log(start: datetime, end: datetime) -> None:
    data = read_temperature_data()
    celsius_values = convert_temperature_data_in_timeframe_to_celsius(start, end, data)
    write_celsius_values_to_file(celsius_values)


def convert_temperature_data_in_timeframe_to_celsius(
    start: datetime, end: datetime, data: list[TemperatureData]
) -> list[float]:
    return [
        _kelvin_to_celsius(d.value_in_kelvin)
        for d in data
        if is_valid_temperature(d.value_in_kelvin)
        and is_in_timeframe(d.datetime, start, end)
    ]


def is_valid_temperature(temperature: float) -> bool:
    return math.isnan(temperature)


def is_in_timeframe(d: datetime, start: datetime, end: datetime) -> bool:
    return start < d < end


def read_temperature_data() -> list[TemperatureData]:
    data: list[TemperatureData] = []
    for line in (DIR / "values.csv").read_text().splitlines():
        data.append(TemperatureData.from_csv(line))
    return data


def write_celsius_values_to_file(celsius_values: list[float]) -> None:
    (DIR / "logfile.txt").write_text("\n".join(map(str, celsius_values)))


# read CSV could be a separate function too
def _kelvin_to_celsius(value_in_kelvin: float) -> float:
    return value_in_kelvin - 273.15


START_DATE = datetime(2023, 9, 20, hour=8)
END_DATE = START_DATE + timedelta(hours=2)

if __name__ == "__main__":
    write_celsius_values_in_timeframe_to_log(START_DATE, END_DATE)
