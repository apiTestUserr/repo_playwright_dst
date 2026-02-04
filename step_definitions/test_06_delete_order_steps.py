from pytest_bdd import scenarios, given, when, then
from utils.logger import get_logger

scenarios("../features/delete_order.feature")
logger = get_logger()
_ctx = {}

@given("I am authenticated with a valid user account")
def authenticated(user_obj):
    assert user_obj is not None

@when("I request to delete my order")
def delete_my_order(order_service, auth_headers, latest_order_id):
    result = order_service.delete_order(latest_order_id, auth_headers)
    _ctx["resp"] = result["response"]
    _ctx["body"] = result.get("body", {})

@then("the order should be successfully deleted")
def verify_delete_success():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.status == 200, f"Expected 200, got {resp.status}: {resp.text()}"
    assert body.get("message") is not None
