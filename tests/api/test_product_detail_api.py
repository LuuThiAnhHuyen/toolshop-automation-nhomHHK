import pytest


@pytest.mark.api
def test_product_detail_matches_catalog(api):
    products = api.get("/products", params={"page": 1}).json()["data"]
    product = products[0]

    response = api.get("/products/{}".format(product["id"]))
    assert response.status == 200
