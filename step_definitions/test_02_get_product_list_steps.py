from pytest_bdd import scenarios, given, when, then
from utils.logger import get_logger

scenarios("../features/get_product_list.feature")
logger = get_logger()
_ctx = {}

@given("I am authenticated with a valid user account")
def i_am_logged_in(user_obj):
    assert user_obj is not None

@when("I request to get all product list")
def get_product_list(product_service, auth_headers):
    result = product_service.get_all_products(auth_headers)
    _ctx["resp"] = result["response"]
    _ctx["body"] = result["body"]

@then("the product list should be successfully retrieved")
def verify_product_list(first_product):
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.ok, f"Expected OK but got {resp.status}: {resp.text()}"
    assert body.get("message") == "All Products fetched Successfully"
    products = body.get("data", [])
    assert products, "Product list is empty"
    first_product.update(products[0])
    logger.info(f"First product captured: {first_product.get('_id', '')}")
