from abc import ABC, abstractmethod

class BasicShape(ABC):
    """Abstract base class for all shapes."""

    def __init__(self, name: str):
        self._name = name
        self._area = 0.0

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, n: str):
        self._name = n

    @property
    def area(self) -> float:
        return self._area

    @abstractmethod
    def calc_area(self) -> None:
        """All subclasses must calculate and set _area here."""
        ...
