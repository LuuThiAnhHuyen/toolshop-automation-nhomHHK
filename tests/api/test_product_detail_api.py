import pytest


@pytest.mark.api
def test_product_detail_matches_catalog(api):
    """A product opened by catalog ID has the same ID, name and price."""
    catalog = api.get("/products", params={"page": 1})
    assert catalog.status == 200, f"Catalog returned HTTP {catalog.status}"
    products = catalog.json()["data"]
    assert products, "The seeded catalog must contain at least one product"
    product = products[0]

    response = api.get(f"/products/{product['id']}")
    assert response.status == 200, f"Product detail returned HTTP {response.status}"
    detail = response.json()
    for field in ("id", "name", "price"):
        assert detail[field] == product[field], (
            f"{field}: catalog={product[field]!r}, detail={detail[field]!r}"
        )
