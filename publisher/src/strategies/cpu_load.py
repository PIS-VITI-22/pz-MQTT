import random
from interfaces.sensor_strategy import SensorStrategy

class CpuLoadStrategy(SensorStrategy):
    def read_value(self) -> dict:
        return {
            "type": "CPU_Load",
            "value": random.randint(10, 90),
            "unit": "Percent"
        }