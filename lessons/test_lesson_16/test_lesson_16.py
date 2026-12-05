import math
from math import pi

# print(math.sqrt(4))
# print(pi)

import requests

# def _request(method, url, **kwargs):
#     response = requests.request(method, url, **kwargs)
#     return response

# def test_get_all_products():
#     response = requests.get("https://practice-api-qa.herokuapp.com/api/products/19195", headers={"accept": "*/*"})
#     # response = requests.request("GET", "https://practice-api-qa.herokuapp.com/api/products/19195", headers={"accept": "*/*"})  # альтернативный запрос через requests.request()
#     # _request("GET", "https://practice-api-qa.herokuapp.com/api/products", headers={"accept": "*/*"})  # альтернативный запрос через requests.request()
#     # print(response)
#     # print(response.status_code)
#     # print(response.url)
#     print(response.json())
#     # print(response.text)
#     # print(response.headers)
#     assert response.status_code == 201, f"status code: expected - 201, actual - {response.status_code}"
#     assert isinstance(response.json()['data']['price'], float)
#     assert isinstance(response.json()['data']['quantity'], int)

def test_my_test(my_list_fixture, default_list):
    print(default_list)
    print(my_list_fixture)
    assert sum(default_list) == 3
    assert sum(my_list_fixture) == 6
