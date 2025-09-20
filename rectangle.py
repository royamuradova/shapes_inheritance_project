from basic_shape import BasicShape

class Rectangle(BasicShape):
    """Rectangle shape with length and width."""

    def __init__(self, l: float, w: float, n: str = "Rectangle"):
        super().__init__(n)
        self._length = float(l)
        self._width = float(w)
        self.calc_area()

    @property
    def length(self): return self._length

    @length.setter
    def length(self, l: float):
        self._length = float(l)
        self.calc_area()

    @property
    def width(self): return self._width

    @width.setter
    def width(self, w: float):
        self._width = float(w)
        self.calc_area()

    def calc_area(self) -> None:
        self._area = self._length * self._width

    def __str__(self):
        return f"{self.name} ({self._length}x{self._width}) area={self.area:.5f}"
