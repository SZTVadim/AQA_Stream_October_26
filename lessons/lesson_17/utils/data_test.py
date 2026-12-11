# def data_for_create_product(name, description, price, quantity):
#     return {'name': name, 'description': description, 'price': price, 'quantity': quantity}
import random
import uuid


def data_for_create_product():
    name = f"name_{uuid.uuid4()}"
    description = f"description_{uuid.uuid4()}"
    price = random.randint(100, 10000)
    quantity = random.randint(1, 10)
    return name, description, price, quantity

