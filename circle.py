import math
from basic_shape import BasicShape

class Circle(BasicShape):
    """Circle shape with center coordinates and radius."""

    def __init__(self, x: float, y: float, r: float, n: str = "Circle"):
        super().__init__(n)
        self._x_center = float(x)
        self._y_center = float(y)
        self._radius = float(r)
        self.calc_area()

    @property
    def x_center(self): return self._x_center

    @property
    def y_center(self): return self._y_center

    @property
    def radius(self): return self._radius

    @radius.setter
    def radius(self, r: float):
        self._radius = float(r)
        self.calc_area()  # area recalculated automatically

    def calc_area(self) -> None:
        self._area = math.pi * (self._radius ** 2)

    def __str__(self):
        return f"{self.name} (r={self._radius}) area={self.area:.5f}"
