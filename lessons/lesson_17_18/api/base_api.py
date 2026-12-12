import requests


class BaseApi:
    BASE_URL = "https://practice-api-qa.herokuapp.com/"

    def get(self, endpoint, id_product=None, **kwargs):
        if id_product:
            return requests.get(f"{self.BASE_URL}{endpoint}/{id_product}", **kwargs)
        else:
            return requests.get(f"{self.BASE_URL}{endpoint}", **kwargs)

    def post(self, endpoint, json=None, **kwargs):
        return requests.post(f"{self.BASE_URL}{endpoint}", json=json, **kwargs)

    def put(self, endpoint, id_product, json=None, **kwargs):
        return requests.put(f"{self.BASE_URL}{endpoint}/{id_product}", json=json, **kwargs)

    def delete(self, endpoint, id_product, **kwargs):
        return requests.delete(f"{self.BASE_URL}{endpoint}/{id_product}", **kwargs)
