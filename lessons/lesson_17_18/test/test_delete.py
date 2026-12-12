def test_delete_product(products_client, product_id):
    response = products_client.delete_product(product_id)
    res_json = response.json()
    assert response.status_code == 200
    assert res_json["success"] is True
    assert ["id", "name", "description", "price", "quantity"] == list(res_json["data"])

    res_get = products_client.get_product(product_id)
    assert res_get.status_code == 404


def test_delete_all_products(products_client):
    list_products = products_client.get_product().json()["data"]
    print(list_products)
    for product in list_products:
        products_client.delete_product(product["id"])
