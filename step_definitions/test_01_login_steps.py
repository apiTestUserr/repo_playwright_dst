from pytest_bdd import scenarios, given, when, then, parsers
from utils.data_loader import get_credentials
from utils.logger import get_logger

scenarios("../features/login.feature")
logger = get_logger()

credentials = get_credentials()["user_credentials"]
_ctx = {}

@given("the API base url is loaded")
def api_base_url_loaded(config):
    logger.info(f"Base URL: {config['base_url']}")
    return config["base_url"]

@when(parsers.parse('I login using "{cred_type}" credentials'))
def login_with_credential(auth_service, cred_type):
    cred = credentials[cred_type]
    result = auth_service.login(cred["userEmail"], cred["userPassword"])
    _ctx["resp"] = result["response"]
    _ctx["body"] = result["body"]

@then("the login should be successful")
def check_login_success():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.status == 200, f"Expected 200 but got {resp.status}"
    assert body.get("token"), "Token not found in response"

@then("the login should fail")
def check_login_failure():
    resp = _ctx["resp"]
    body = _ctx["body"]
    assert resp.status in [400, 401], f"Expected 400/401 but got {resp.status}"
    # keep message flexible
    assert body.get("message") is not None
