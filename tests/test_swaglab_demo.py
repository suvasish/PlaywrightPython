# T1: Login to the site - https://www.saucedemo.com/
import re
import time

from playwright.sync_api import Page, expect


def test_login_to_swaglab_demo(page: Page):
    page.goto("https://www.saucedemo.com/")
    expect(page.get_by_text("Swag Labs")).to_be_visible()
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    expect(page).to_have_url(re.compile(r".*/inventory.*"))

    inventory_item_backpack = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    inventory_item_backpack.get_by_role("button", name="Add to cart").click()
    inventory_item_red_tshirt = page.locator(".inventory_item").filter(has_text="Test.allTheThings() T-Shirt (Red)")
    inventory_item_red_tshirt.get_by_role("button", name="Add to cart").click()

    shopping_cart = page.locator("#shopping_cart_container")
    shopping_cart.click()
    expect(page).to_have_url(re.compile(r".*/cart.*"))
    expect(shopping_cart).to_contain_text("2")
    time.sleep(5)


# Closure function
# The 3 Rules to Form a Closure
# You must have a nested function (a function inside a function).
# The inner function must reference a variable belonging to the outer function.
# The outer function must return the inner function.

def outer_function(x):
    def inner_function(y):
        return x + y
    return inner_function

closure_func = outer_function(1)
result = closure_func(5)
print(result)# This will return 15

def make_tip_calculator(tip_percentage):
    # This is the outer function's variable (the "backpack")
    percentage = tip_percentage / 100

    def calculate_bill(total):
        # The inner function can see and use 'percentage'
        return total + (total * percentage)

    return calculate_bill

a = make_tip_calculator(10)
b = make_tip_calculator(20)

print(a(100))
print(b(100))