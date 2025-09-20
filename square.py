from rectangle import Rectangle

class Square(Rectangle):
    """Square inherits from Rectangle but uses one side length."""

    def __init__(self, s: float, n: str = "Square"):
        self._side = float(s)
        super().__init__(s, s, n)
        self.name = n  # ensure base name is set

    @property
    def side(self): return self._side

    @side.setter
    def side(self, s: float):
        self._side = float(s)
        self.length = s
        self.width = s  # triggers area recalculation

    def __str__(self):
        return f"{self.name} (side={self._side}) area={self.area:.5f}"
