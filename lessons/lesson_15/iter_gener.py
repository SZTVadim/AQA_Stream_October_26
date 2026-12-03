# Генераторы м Итераторы

# Итераторы
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def __str__(self):
        return f"{self.brand} {self.model} {self.year}"


class CarLot:
    def __init__(self, cars):
        self.cars = cars
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.cars):
            car = self.cars[self.index]
            self.index += 1
            return car
        else:
            raise StopIteration


# Использование итератора:
# lot = CarLot([
#     Car("Toyota", "Corolla", 2020),
#     Car("Honda", "Civic", 2019),
#     Car("Ford", "Mustang", 2021)
# ])
#
#
# for car in lot:
#     print(car)

# Генератор
def car_factory(total):
    """Генератор, имитирующий производство автомобилей."""
    for i in range(1, total + 1):
        yield Car("BrandX", f"Model-{i}", 2020 + i)


# for car in car_factory(3):
#     print(car)
#
factory = car_factory(5)

print(next(factory))
print(next(factory))
print(next(factory))
print(next(factory))
print(next(factory))
print(next(factory))