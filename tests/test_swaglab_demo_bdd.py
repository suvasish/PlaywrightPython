import re

import pytest
from playwright.sync_api import expect
from pytest_bdd import scenario, given, when, then, parsers


@pytest.fixture
def shared_data():
    return {}

@scenario("sacuedemo_login.feature", "Login to Sauce lab demo site")
def test_login(shared_data):
    pass


@given('I am on the sauce lab site')
def navigate_to_sacue_demo_site(browser_instance, shared_data):
    browser_instance.goto("https://www.saucedemo.com/")
    shared_data["page"] = browser_instance

@when(parsers.parse('I enter valid {username} and {password}'))
def enter_valid_username_and_password(username, password, shared_data):
    page = shared_data["page"]
    expect(page.get_by_text("Swag Labs")).to_be_visible()
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)

@when('I click on the login button')
def click_on_login_button(shared_data):
    page = shared_data["page"]
    page.locator("#login-button").click()

@then('I am logged in successfully and taken to the inventory page')
def see_login_page(shared_data):
    page = shared_data["page"]
    expect(page).to_have_url(re.compile(r".*/inventory.*"))