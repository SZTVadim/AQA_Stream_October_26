def test_get_product(products_client, setup_teardown_product):
    response = products_client.get_product(setup_teardown_product)
    response_json = response.json()
    print(4)

    assert response.status_code == 200
    assert response_json["data"]["id"] == setup_teardown_product
    assert set(response_json) == {'success', 'data'}
    assert set(response_json["data"]) == {'id', 'name', 'description', 'price', 'quantity'}
