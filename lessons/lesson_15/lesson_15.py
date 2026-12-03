# with open("my_file.txt", "w") as my_file:  # Записываем что-то в файл, но если файла нет,
#     # он будет создан и данные будут записаны
#     my_file.write("""Менеджеры контекста управляют ресурсами (например, файлами, сетевыми соединениями, базами данных) и гарантируют корректное освобождение ресурсов, даже если в коде произошла ошибка.
#
# Контекстный менеджер автоматически выполняет операции “открыть → использовать → закрыть”, избавляя разработчика от ручного контроля.""")
#
# with open("my_file.txt", "r") as my_file:  # Вычитываем файл
#     for line in my_file:
#         print(line.strip())
#
# with open("my_file.txt", "a") as my_file:  # Записываем что-то в конец файла
#     my_file.write("\nДоп строка")
#
# import sqlite3
#
# with sqlite3.connect("lesson_15.db") as conn:  # Пример подключения к БД
#     for row in conn.execute("select * from users"):
#         print(row)
import sys
from dataclasses import dataclass


# Пример с сервисным обслуживанием автомбиля
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def service_check(self):
        # Метод имитирует проверку автомобиля в сервисе
        print(f"Проводится диагностика автомобиля {self.brand} {self.model}.")

    def __str__(self):
        return f"{self.brand} {self.model}"


class CarService:
    def __init__(self, car: Car):
        self.car = car

    def __enter__(self):
        # Код, выполняющийся при входе в контекст
        print(f"Автомобиль {self.car} поступил в сервисное обслуживание.")
        # Например, можно открыть соединение с оборудованием диагностики
        return self.car

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Код, выполняющийся при выходе из контекста
        if exc_type is not None:
            print(f"Во время обслуживания автомобиля {self.car} произошла ошибка: {exc_val}")
        print(f"Автомобиль {self.car} покидает сервисное обслуживание.")
        # Здесь можно закрыть соединения, освободить ресурсы и т.д.
        # Возвращаем False, чтобы исключения, если они есть, не подавлялись.
        return False


car = Car("Toyota", "Camry")
# print(car)

service = CarService(car)

# Без контекстного менеджера
# try:
#     service.__enter__()
#     print("Выполняется работа")
#     raise ValueError("Error!")
#     print("Работа завершена")
# finally:
#     service.__exit__(*sys.exc_info())
#     print(sys.exc_info())


# С контекстным менеджером
# with CarService(car) as car_serv:
#     print("Выполняется работа")
#     raise ValueError("Error!")
#     print("Работа завершена")


 # dataclass
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name={self.name}, age={self.age})"


    def __eq__(self, other):
        if not isinstance(other, Person):
            return False
        return self.name == other.name and self.age == other.age

@dataclass
class PersonData:
    name: str
    age: int

person1 = Person("Иван", 25)
person2 = Person("Иван", 25)

person3 = PersonData("Иван", 25)
person4 = PersonData("Иван", 25)

print(person1)
print(person3)
print(person1 == person2)
print(person3 == person4)
print(person1 == person3)