def test_get_product(products_client, setup_teardown_product):
    response = products_client.get_product(setup_teardown_product)
    response_json = response.json()
    assert response.status_code == 200
    assert len(response_json) > 0

