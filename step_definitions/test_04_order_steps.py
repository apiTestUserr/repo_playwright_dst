from pytest_bdd import scenarios, given, when, then, parsers
from utils.logger import get_logger

scenarios("../features/order.feature")
logger = get_logger()
_ctx = {}

@given("I am logged in with a valid user")
def i_am_logged_in(user_obj):
    assert user_obj is not None

@when(parsers.parse('I try to place an order using "{order_type}" data'))
def place_order(order_service, auth_headers, test_data, order_type, first_product):
    order_data = test_data["order_list"].get(order_type)
    if not order_data:
        raise ValueError(f"Invalid order type: {order_type}")

    # If user didn't set productOrderedId in test_data, we can reuse captured first_product id for valid_order.
    if order_type == "valid_order" and (order_data.get("productOrderedId","").startswith("{") or not order_data.get("productOrderedId")):
        product_id = first_product.get("_id")
        assert product_id, "No product id available. Run get product list scenario first."
        order_data = dict(order_data)
        order_data["productOrderedId"] = product_id

    payload = {"orders": [order_data]}
    result = order_service.create_order(payload, auth_headers)
    _ctx["resp"] = result["response"]
    _ctx["body"] = result["body"]

@then("the creation order should be successful")
def verify_create_order_success():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.status == 201, f"Expected 201 but got {resp.status}: {resp.text()}"
    assert body.get("message") is not None

@then("the order creation should fail")
def verify_order_creation_failure():
    resp = _ctx["resp"]
    assert resp.status in [400, 422], f"Expected failure status but got {resp.status}: {resp.text()}"
