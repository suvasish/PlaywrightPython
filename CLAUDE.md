# PlaywrightPython — Project Context

## What this project is
A Playwright + Python test automation framework built for learning and practice. Tests run against public demo sites.

## Target sites
- **https://www.saucedemo.com/** — Swag Labs demo (login, cart, inventory)
- **https://rahulshettyacademy.com/client** — E-commerce demo (login, orders, API + UI hybrid tests)

## Project structure
```
conftest.py              # pytest fixtures: browser_instance (chromium/firefox via --browser-type)
tests/
  test_swaglab_demo.py   # Saucedemo UI tests + Python closure examples
  test_apis.py           # API + UI hybrid tests, network interception, session token injection
  test_saucedemo_login_AI.py
  test_swaglab_demo_bdd.py
  features/sacuedemo_login.feature  # BDD feature file
pages/
  login_page.py          # LoginPage POM class (rahulshettyacademy)
  dashboard_page.py      # Dashboard POM class
utils/
  api_base.py            # APIUtils — create_order(), get_token()
data/
  login_credentials.json # Parametrized test credentials
oop/                     # Python OOP learning files
```

## How to run tests
```bash
# Default (chromium, headless)
pytest tests/

# Specific file
pytest tests/test_swaglab_demo.py

# Firefox
pytest tests/ --browser-type=firefox

# With print output
pytest tests/ -s
```

## Test credentials (rahulshettyacademy)
- Email: onlysarker@gmail.com
- Password: Abcd1234
- Data file: `data/login_credentials.json`

## Key patterns in use
- **Page Object Model (POM)** — pages/ directory
- **API + UI hybrid** — create order via API, verify via UI
- **Network interception** — `page.route()` to mock or redirect API responses
- **Session token injection** — `page.add_init_script()` to set localStorage token
- **Parametrize** — `@pytest.mark.parametrize` reading from JSON data file
- **BDD** — pytest-bdd with .feature files in tests/features/

## Python concepts practiced here
- Closures (outer/inner functions)
- OOP (see oop/ directory)
- Fixtures and conftest