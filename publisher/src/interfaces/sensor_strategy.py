from abc import ABC, abstractmethod

class SensorStrategy(ABC):
    """
    Абстрактна стратегія (Інтерфейс).
    Визначає єдиний контракт для всіх типів сенсорів.
    """

    @abstractmethod
    def read_value(self) -> dict:
        pass