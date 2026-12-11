import pytest

from lessons.lesson_17.api.products_api import ProductsApi
from lessons.lesson_17.utils.data_test import data_for_create_product


@pytest.fixture
def products_client():
    return ProductsApi()


@pytest.fixture
def product_id(products_client):
    data = data_for_create_product()
    response = products_client.create_product(*data)
    product_id = response.json()["data"]["id"]
    return product_id


@pytest.fixture
def teardown_product(products_client):
    list_id = []
    yield list_id
    if len(list_id) > 0:
        for i in list_id:
            products_client.delete_product(i)

