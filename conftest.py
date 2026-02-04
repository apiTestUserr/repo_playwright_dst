import datetime
import pytest
from playwright.sync_api import APIRequestContext, Playwright

from utils.data_loader import get_config, get_credentials, get_test_data
from utils.logger import get_logger
from services.auth_service import AuthService
from services.product_service import ProductService
from services.cart_service import CartService
from services.order_service import OrderService
from typing import Generator
from playwright.sync_api import APIRequestContext, Playwright

logger = get_logger()

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="qa", help="dev, qa, stage, prod")


# Fixtures Techniques
@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")
    full = get_config()
    if env not in full["environments"]:
        raise ValueError(f"Invalid  environment: {env}")
    return {
        "env": env,
        "base_url": full["environments"][env]["base_url"],
        "headers": full["shared"]["headers"],
        "endpoints": full["shared"]["endpoints"],
        "timeout": full["shared"].get("timeout", 30),
        "retries": full["shared"].get("retries", 0),
    }

@pytest.fixture(scope="session")
def test_data():
    return get_test_data()



@pytest.fixture(scope="session")
def api_context(playwright: Playwright) -> Generator[APIRequestContext, None, None]:
    ctx = playwright.request.new_context(
        extra_http_headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    )
    yield ctx
    ctx.dispose()   # apres l'ouverture de la session, le dispose ferme les ressources, sessions, vider le cash

# Fixtures Services - instanciation des classes services une seule fois ici
@pytest.fixture(scope="session")
def auth_service(api_context: APIRequestContext, config):
    auth = AuthService(api_context, config["base_url"], config["endpoints"], config["headers"]) # insctanciatin de l'objet auth de type la calsse AutheSevcie

    return auth

@pytest.fixture(scope="session")
def product_service(api_context: APIRequestContext, config):
    return ProductService(api_context, config["base_url"], config["endpoints"], config["headers"])

@pytest.fixture(scope="session")
def cart_service(api_context: APIRequestContext, config):
    return CartService(api_context, config["base_url"], config["endpoints"], config["headers"])

@pytest.fixture(scope="session")
def order_service(api_context: APIRequestContext, config):
    return OrderService(api_context, config["base_url"], config["endpoints"], config["headers"])

@pytest.fixture(scope="session")
def user_obj(auth_service: AuthService):
    creds = get_credentials()["user_credentials"]["valid_user"]
    result = auth_service.login(creds["userEmail"], creds["userPassword"])
    resp, body = result["response"], result["body"]
    assert resp.ok, f"Login failed: {resp.status} - {resp.text()}"
    token = body.get("token")
    user_id = body.get("userId")
    assert token, "token missing"
    assert user_id, "userId missing"
    return {"token": token, "userId": user_id, "raw": body}

@pytest.fixture(scope="session")
def auth_headers(user_obj, config):
    # If API requires Bearer, change to: f"Bearer {user_obj['token']}"
    return {"Authorization": user_obj["token"], **config["headers"]}

@pytest.fixture(scope="session")
def first_product():
    # mutable container filled during product list test
    return {}

@pytest.fixture(scope="module")
def latest_order_id(order_service: OrderService, auth_headers, user_obj):
    result = order_service.get_orders_for_customer(user_obj["userId"], auth_headers)
    resp, body = result["response"], result["body"]
    assert resp.ok, f"Get orders failed: {resp.status} - {resp.text()}"
    data = body.get("data", [])
    assert data, "No orders found for this user"
    return data[0].get("_id")

def pytest_html_report_title(report):
    report.title = "API Test Report"
    report.subtitle = "Playwright API + Service Object Model"

def pytest_metadata(metadata):
    metadata.clear()
    metadata["Framework"] = "Service Object Model"
    metadata["Runner"] = "pytest"

def pytest_configure(config):
    now = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"reports/report_{now}.html"
