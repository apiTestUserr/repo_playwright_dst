from pytest_bdd import scenarios, given, when, then
from utils.logger import get_logger

scenarios("../features/add_to_cart.feature")
logger = get_logger()
_ctx = {}

@given("I am authenticated with a valid user account")
def i_am_logged_in(user_obj):
    assert user_obj is not None

@when("I request add product to my cart")
def add_to_cart(cart_service, user_obj, auth_headers, first_product):
    assert first_product, "first_product is empty. Run product list scenario first or ensure fixture is filled."
    result = cart_service.add_to_cart(user_obj["userId"], first_product, auth_headers)
    _ctx["resp"] = result["response"]
    _ctx["body"] = result["body"]

@then("the product added to my cart")
def verify_product_added():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.ok, f"Add to cart failed: {resp.status}: {resp.text()}"
    assert body.get("message") == "Product Added To Cart"
