from lessons.lesson_17_18.api.base_api import BaseApi


class ProductsApi(BaseApi):
    ENDPOINT = "api/products"

    def create_product(self, name=None, description=None, price=None, quantity=None):
        data = {"name": name, "description": description, "price": price, "quantity": quantity}
        return self.post(self.ENDPOINT, json=data)

    def get_product(self, id_product=None):
        return self.get(self.ENDPOINT, id_product)

    def delete_product(self, id_product):
        return self.delete(self.ENDPOINT, id_product)
