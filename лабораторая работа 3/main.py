class Book:
    """ Базовый класс книги. """
    def __init__(self, name: str, author: str):
        self.name = name
        self.author = author



    @property
    def name(self):
        """
        Название книги нельзя изменить.
        """
        return self.name

    @property
    def author(self):
        """
        Имя автора нельзя изменить.
        """
        return self.author

    def __str__(self):
        return f"Книга {self.name}. Автор {self.author}"

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r})"


class PaperBook(Book):
    def __init__(self, name: str, author: str, pages: int):
        self.name = name
        self.author = author
        self.pages = pages

    @property
    def pages(self):
        """
        Свойство для получения количества страниц.
        """
        return self.pages

    @pages.setter
    def pages(self, value: int):
        """
        Свойство для установки количества страниц с проверкой значений.

        :param value: Новое значение количества страниц.
        :raises TypeError: Если переданное значение не является целым числом.
        :raises ValueError: Если количество страниц меньше или равно нулю.
        """
        if not isinstance(value, int):
            raise TypeError("Количество страниц должно быть целым числом.")
        if value <= 0:
            raise ValueError("Количество страниц должно быть больше нуля.")
        self._pages = value

    def __str__(self):
        return f"Книга {self.name}. Автор {self.author}. Количество страниц: {self.pages}"

    def __repr__(self):
        """
        Переопределение метода __repr__.
        Возвращает строку, которая позволяет однозначно идентифицировать бумажную книгу.
        """
        return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r}, pages={self.pages})"


class AudioBook:
    def __init__(self, name: str, author: str, duration: float):
        self.name = name
        self.author = author
        self.duration = duration

    @property
    def duration(self):
        """
        Свойство для получения продолжительности аудиокниги.
        """
        return self.duration

    @duration.setter
    def duration(self, value: float):
        """
        Свойство для установки продолжительности с проверкой значений.

        :param value: Новое значение продолжительности аудиокниги.
        :raises TypeError: Если переданное значение не является числом.
        :raises ValueError: Если продолжительность меньше или равна нулю.
        """
        if not isinstance(value, (int, float)):
            raise TypeError("Продолжительность должна быть числом.")
        if value <= 0:
            raise ValueError("Продолжительность должна быть больше нуля.")
        self.duration = value

    def __str__(self):
        return f"Книга {self.name}. Автор {self.author}. Продолжительность: {self.duration} часов"

    def __repr__(self):
        """
        Переопределение метода __repr__.
        """
        return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r}, duration={self.duration})"