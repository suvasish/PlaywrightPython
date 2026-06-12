
import pytest

def pytest_addoption(parser):
    parser.addoption(
            "--browser-type", action="store", default="chromium",
        help="Browser engine: chromium or firefox"
    )

@pytest.fixture
def browser_instance(playwright, request):
    browser = request.config.getoption("browser_type")
    if browser == "firefox":
        browser_engine = playwright.firefox.launch(headless=True)
    else:
        browser_engine = playwright.chromium.launch(headless=True)

    context = browser_engine.new_context()
    page = context.new_page()
    yield page
    page.close()
    context.close()
    browser_engine.close()
