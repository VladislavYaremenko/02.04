class Car:
    def __init__(self, model, year, manufacturer, engine_volume, color, price):
        self.__model = model
        self.__year = year
        self.__manufacturer = manufacturer
        self.__engine_volume = engine_volume
        self.__color = color
        self.__price = price
    @property
    def model(self) -> str:
        return self.__model

    @model.setter
    def model(self, value: str) -> None:
        self.__model = value

    @property
    def year(self) -> int:
        return self.__year

    @year.setter
    def year(self, value: int) -> None:
        self.__year = value

    @property
    def manufacturer(self) -> str:
        return self.__manufacturer

    @manufacturer.setter
    def manufacturer(self, value: str) -> None:
        self.__manufacturer = value

    @property
    def engine_volume(self) -> float:
        return self.__engine_volume

    @engine_volume.setter
    def engine_volume(self, value: float) -> None:
        self.__engine_volume = value

    @property
    def color(self) -> str:
        return self.__color

    @color.setter
    def color(self, value: str) -> None:
        self.__color = value

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        self.__price = value

    def input_data(self):
        self.model = input("Модель: ")
        self.year = int(input("Рік: "))
        self.manufacturer = input("Виробник: ")
        self.engine_volume = float(input("Об'єм двигуна: "))
        self.color = input("Колір: ")
        self.price = float(input("Ціна: "))

    def display(self):
        print(f"Модель: {self.model}")
        print(f"Рік: {self.year}")
        print(f"Виробник: {self.manufacturer}")
        print(f"Об'єм двигуна: {self.engine_volume}")
        print(f"Колір: {self.color}")
        print(f"Ціна: {self.price}")

class Book:
    def __init__(self, title, year, publisher, genre, author, price):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def input_data(self):
        self.title = input("Назва книги: ")
        self.year = int(input("Рік видання: "))
        self.publisher = input("Видавець: ")
        self.genre = input("Жанр: ")
        self.author = input("Автор: ")
        self.price = float(input("Ціна: "))

    def display(self):
        print(f"Назва: {self.title}")
        print(f"Рік: {self.year}")
        print(f"Видавець: {self.publisher}")
        print(f"Жанр: {self.genre}")
        print(f"Автор: {self.author}")
        print(f"Ціна: {self.price}")

class Stadium:
    def __init__(self, name, open_date, country, city, capacity):
        self.name = name
        self.open_date = open_date
        self.country = country
        self.city = city
        self.capacity = capacity

    def input_data(self):
        self.name = input("Назва стадіону: ")
        self.open_date = input("Дата відкриття: ")
        self.country = input("Країна: ")
        self.city = input("Місто: ")
        self.capacity = int(input("Місткість: "))

    def display(self):
        print(f"Назва: {self.name}")
        print(f"Дата відкриття: {self.open_date}")
        print(f"Країна: {self.country}")
        print(f"Місто: {self.city}")
        print(f"Місткість: {self.capacity}")

car = Car("Car1", 2007, "BMW", 4.4, "White", 40000)
car.display()
print()
book = Book("Book Name 1", 1986, "Publisher 1", "Horror", "Author 1", 564)
book.display()
print()
stadium = Stadium("Олімпійський", "1923", "Ukraine", "Kyiv", 70050)
stadium.display()