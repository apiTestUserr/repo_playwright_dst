# Playwright API Testing - Service Object Model (SOM) - Full Features

This project is a **Service Object Model** (API equivalent of Page Object Model):
- `services/` contains API services (Auth, Product, Cart, Order)
- `step_definitions/` orchestrates BDD steps and assertions
- `features/` contains the same feature set as the original project:
  - login, get product list, add to cart, order, customer order, delete order

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Configure
Edit:
- `data/config.json` (base_url per env)
- `data/credentials.json`
- `data/test_data.json` (order payloads)

## Run
```bash
pytest --env=stage
```

## Notes
- For `valid_order`, if `productOrderedId` is not set in `test_data.json`, the framework will reuse the first product id captured by the product list scenario.
- If your API requires `Bearer <token>`, update the `auth_headers` fixture in `conftest.py`.
