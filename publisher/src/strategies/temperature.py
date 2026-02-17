import random
from interfaces.sensor_strategy import SensorStrategy

class TemperatureSensorStrategy(SensorStrategy):
    def read_value(self) -> dict:
        return {
            "type": "Temperature",
            "value": round(random.uniform(20.0, 30.0), 2),
            "unit": "Celsius"
        }