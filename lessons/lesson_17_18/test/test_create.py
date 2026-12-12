import pytest

from lessons.lesson_17_18.utils.data_test import data_for_create_product
from lessons.lesson_17_18.utils.error_text import err_without_name, err_without_description, err_without_price, \
    err_without_quantity


def test_create_product(products_client, teardown_product):
    data = data_for_create_product()
    response = products_client.create_product(*data)
    res_json = response.json()
    res_data = res_json['data']
    id_product = res_data["id"]
    teardown_product.append(id_product)

    assert response.status_code == 201
    assert res_json["success"] == True
    assert isinstance(res_data["id"], int)
    assert res_data["name"] == data[0]
    assert res_data["description"] == data[1]
    assert res_data["price"] == data[2]
    assert res_data["quantity"] == data[3]


@pytest.mark.parametrize("missing_field, expected_error", [("name", err_without_name),
                                                           ("description", err_without_description),
                                                           ("price", err_without_price),
                                                           ("quantity", err_without_quantity)],
                         ids=["without_name", "without_description", "without_price", "without_quantity"])
def test_create_product_without_param(products_client, missing_field, expected_error):
    """вид теста с параметризацией вариант 1"""
    data = list(data_for_create_product())
    payload = {
        "name": data[0],
        "description": data[1],
        "price": data[2],
        "quantity": data[3],
    }
    payload.pop(missing_field)
    response = products_client.create_product(**payload)
    res_json = response.json()

    assert response.status_code == 400
    assert res_json["success"] == False
    assert res_json["error"] == expected_error


@pytest.mark.parametrize("missing_field, expected_error", [
    pytest.param("name", err_without_name, id="name_without_name"),
    pytest.param("description", err_without_description, id="description_without_description"),
    pytest.param("price", err_without_price, id="price_without_price"),
    pytest.param("quantity", err_without_quantity, id="quantity_without_quantity")])
def test_create_product_without_param(products_client, missing_field, expected_error):
    """вид теста с параметризацией вариант 2"""

    data = list(data_for_create_product())
    payload = {
        "name": data[0],
        "description": data[1],
        "price": data[2],
        "quantity": data[3],
    }
    payload.pop(missing_field)
    response = products_client.create_product(**payload)
    res_json = response.json()

    assert response.status_code == 400
    assert res_json["success"] == False
    assert res_json["error"] == expected_error
