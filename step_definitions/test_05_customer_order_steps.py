from pytest_bdd import scenarios, given, when, then
from utils.logger import get_logger

scenarios("../features/customer_order.feature")
logger = get_logger()
_ctx = {}

@given("I am authenticated with a valid user account")
def i_am_logged_in(user_obj):
    assert user_obj is not None

@when("I request the details of my order")
def get_order_details(order_service, auth_headers, user_obj):
    result = order_service.get_orders_for_customer(user_obj["userId"], auth_headers)
    _ctx["resp"] = result["response"]
    _ctx["body"] = result["body"]

@then("the order details should be successfully retrieved")
def verify_order_success():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.status == 200, f"Expected 200 but got {resp.status}: {resp.text()}"
    assert body.get("message") is not None
