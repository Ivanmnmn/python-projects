import math

class Rectangle:
    """Класс прямоугольник, хранит ширину и высоту."""
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def set_width(self, width: float):
        """Устанавливает новую ширину."""
        self.width = width

    def set_height(self, height: float):
        """Устанавливает новую высоту."""
        self.height = height

    def get_area(self) -> float:
        """Возвращает площадь (ширина * высота)."""
        return self.width * self.height

    def get_perimeter(self) -> float:
        """Возвращает периметр (2*(ширина+высота))."""
        return 2 * (self.width + self.height)

    def get_diagonal(self) -> float:
        """Возвращает длину диагонали (теорема Пифагора)."""
        return math.sqrt(self.width ** 2 + self.height ** 2)

    def get_picture(self) -> str:
        """
        Возвращает изображение прямоугольника из строк '*'.
        Если ширина или высота больше 50, возвращает сообщение об ошибке.
        """
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        # Строим картинку: каждая строка состоит из '*' повторённых width раз и символа новой строки
        return ('*' * self.width + '\n') * self.height

    def get_amount_inside(self, shape) -> int:
        """
        Возвращает количество раз, которое фигура shape (прямоугольник или квадрат)
        может поместиться внутрь текущего прямоугольника без поворотов.
        """
        return (self.width // shape.width) * (self.height // shape.height)

    def __str__(self) -> str:
        return f"Rectangle(width={self.width}, height={self.height})"


class Square(Rectangle):
    """Квадрат — подкласс Rectangle, все стороны равны."""
    def __init__(self, side: float):
        # Инициализируем как прямоугольник с равными сторонами
        super().__init__(side, side)

    def set_side(self, side: float):
        """Устанавливает новую длину стороны (меняет и ширину, и высоту)."""
        self.width = side
        self.height = side

    def set_width(self, side: float):
        """Переопределённый метод: при изменении ширины квадрат остаётся квадратом."""
        self.set_side(side)

    def set_height(self, side: float):
        """Переопределённый метод: при изменении высоты квадрат остаётся квадратом."""
        self.set_side(side)

    def __str__(self) -> str:
        return f"Square(side={self.width})"