from lessons.lesson_17.utils.data_test import data_for_create_product


def test_create_product(products_client, teardown_product):
    data = data_for_create_product()
    response = products_client.create_product(*data)
    res_json = response.json()
    res_data = res_json['data']
    id_product = res_data["id"]
    teardown_product.append(id_product)


    assert res_json["success"] == True
    assert isinstance(res_data["id"], int)
    assert res_data["name"] == data[0]
    assert res_data["description"] == data[1]
    assert res_data["price"] == data[2]
    assert res_data["quantity"] == data[3]







