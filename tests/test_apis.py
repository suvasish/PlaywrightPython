import json
import re
import time

import pytest
from playwright.sync_api import APIRequestContext, Playwright, Page, expect

from pages.dashboard_page import Dashboard
from pages.login_page import LoginPage
from utils.api_base import APIUtils


# Access test data file
with open('data/login_credentials.json') as f:
    creds = json.load(f)
    test_data = creds['login_credentials']

# Excercie: Mix of UI and API automation of "https://rahulshettyacademy.com/client"
@pytest.mark.parametrize('cred', test_data)
def test_ui_and_api(playwright: Playwright, page: Page, cred):
    # T1: Create order -> Get orderID (using API's)
    email = cred['email']
    password = cred['password']
    api_utils = APIUtils()
    response = api_utils.create_order(playwright, email, password)
    print(f"RESP {response}")
    order_id = response["orders"][0]
    print(f"ORDER ID {order_id}")

    # T2: Log in
    page.goto("https://rahulshettyacademy.com/client")
    expect(page.get_by_role("heading", name="Log in")).to_be_visible()
    page.get_by_placeholder("email@example.com").fill("onlysarker@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Abcd1234")
    page.get_by_role("button", name="login").click()


    # # Add product to cart (UI)
    # card = page.locator(".card").filter(has_text="iphone 13 pro")
    # expect(card.locator("b")).to_have_text("iphone 13 pro")
    # card.get_by_role("button", name=" Add To Cart").click()
    # page.locator('button[routerlink="/dashboard/cart"]').click()

    # T3: Orders History page -> confirm order present -> view Details -> Verify
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_role("heading", name="Your Orders")).to_be_visible()
    ordered_item = page.locator('tr').filter(has_text=order_id)
    ordered_item.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    oder_summary_container = page.locator(".email-container")
    expect(oder_summary_container.locator(".row").filter(has_text="Order Id")).to_contain_text(order_id)

    # time.sleep(5)


def handle_route(route):
    fake_response = {"data":[],"message":"No Orders"}
    print(f"ROUTE request url: {route.request.url}")
    route.fulfill(
        json=fake_response,
    )

def test_network_interception_mock_api_response(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", handle_route)
    expect(page.get_by_role("heading", name="Log in")).to_be_visible()
    page.get_by_placeholder("email@example.com").fill("onlysarker@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Abcd1234")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name="ORDERS").click()
    expect(page.locator(".mt-4")).to_contain_text("You have No Orders to show at this time.")

def handle_route(route):
    fake_response = {"data":[],"message":"No Orders"}
    print(f"ROUTE request url: {route.request.url}")
    route.fulfill(
        json=fake_response,
    )

def handle_route_request(route):
    route.continue_(
        url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6a1805d617ee3e78baa39781"
    )

def test_network_interception_api_request(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", handle_route_request)
    expect(page.get_by_role("heading", name="Log in")).to_be_visible()
    page.get_by_placeholder("email@example.com").fill("onlysarker@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Abcd1234")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    time.sleep(5)

@pytest.mark.parametrize('cred', test_data)
def test_injecting_session_token(playwright: Playwright, cred):
    email = cred['email']
    password = cred['password']
    api_util = APIUtils()
    token = api_util.get_token(playwright, email, password)
    browser_context = playwright.chromium.launch(headless=False)
    context = browser_context.new_context()
    page = context.new_page()
    # Script to inject session token
    page.add_init_script(f"""localStorage.setItem('token', '{token}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()



@pytest.mark.parametrize('cred', test_data)
def test_login_credentials_from_file(playwright: Playwright, browser_instance, cred):
    email = cred['email']
    password = cred['password']
    print(f"Email: {email} Password: {password}")

    # T1: Create order -> Get orderID (using API's)
    api_utils = APIUtils()
    response = api_utils.create_order(playwright, email, password)
    print(f"RESP {response}")
    order_id = response["orders"][0]
    print(f"ORDER ID {order_id}")

    login_page = LoginPage(browser_instance)
    login_page.navigate()
    login_page.login(email, password)

    # T3: Orders History page -> confirm order present -> view Details -> Verify
    dashboard_page = Dashboard(browser_instance)
    dashboard_page.visit_orders_page()

    # expect(page.get_by_role("heading", name="Your Orders")).to_be_visible()
    # ordered_item = page.locator('tr').filter(has_text=order_id)
    # ordered_item.get_by_role("button", name="View").click()
    # expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    # oder_summary_container = page.locator(".email-container")
    # expect(oder_summary_container.locator(".row").filter(has_text="Order Id")).to_contain_text(order_id)

    time.sleep(3)
