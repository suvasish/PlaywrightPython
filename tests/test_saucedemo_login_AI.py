"""
Login test cases for https://www.saucedemo.com/
Covers: positive, negative, and edge cases
"""
import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
VALID_PASSWORD = "secret_sauce"


# ─────────────────────────── POSITIVE ────────────────────────────

def test_login_standard_user(page: Page):
    """Valid credentials → redirected to inventory page."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")


def test_login_problem_user(page: Page):
    """problem_user can log in despite known UI bugs post-login."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("problem_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")


def test_login_performance_glitch_user(page: Page):
    """performance_glitch_user eventually lands on inventory (slow login)."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("performance_glitch_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    # Allow up to 10 s for the slow login to complete
    expect(page).to_have_url(f"{BASE_URL}inventory.html", timeout=10_000)


def test_login_error_user(page: Page):
    """error_user can log in successfully."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("error_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")


def test_login_visual_user(page: Page):
    """visual_user can log in successfully."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("visual_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")


def test_login_page_title_and_logo(page: Page):
    """Login page renders the Swag Labs branding before login."""
    page.goto(BASE_URL)
    expect(page).to_have_title("Swag Labs")
    expect(page.locator(".login_logo")).to_have_text("Swag Labs")


def test_login_button_is_visible_and_enabled(page: Page):
    """Login button is rendered and clickable on page load."""
    page.goto(BASE_URL)
    expect(page.locator("#login-button")).to_be_visible()
    expect(page.locator("#login-button")).to_be_enabled()


def test_logout_and_login_again(page: Page):
    """User can log out and then log back in."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")

    page.locator("#react-burger-menu-btn").click()
    page.get_by_role("link", name="Logout").click()
    expect(page).to_have_url(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")


# ─────────────────────────── NEGATIVE ────────────────────────────

def test_login_locked_out_user(page: Page):
    """locked_out_user receives a specific locked-out error message."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("locked_out_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Sorry, this user has been locked out."
    )
    expect(page).to_have_url(BASE_URL)


def test_login_wrong_password(page: Page):
    """Valid username + wrong password → error, stays on login page."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username and password do not match"
    )
    expect(page).to_have_url(BASE_URL)


def test_login_wrong_username(page: Page):
    """Non-existent username + valid password → error."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("unknown_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username and password do not match"
    )


def test_login_empty_username(page: Page):
    """Empty username field → error asking for username."""
    page.goto(BASE_URL)
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username is required"
    )


def test_login_empty_password(page: Page):
    """Empty password field → error asking for password."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Password is required"
    )


def test_login_both_fields_empty(page: Page):
    """Both fields empty → error asking for username first."""
    page.goto(BASE_URL)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username is required"
    )


def test_login_wrong_credentials_shows_error_icon(page: Page):
    """Error state adds an error icon (×) to both input fields."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("bad_user")
    page.locator("#password").fill("bad_pass")
    page.locator("#login-button").click()
    expect(page.locator("#user-name + .error_icon")).to_be_visible()
    expect(page.locator("#password + .error_icon")).to_be_visible()


def test_error_message_dismissible(page: Page):
    """Clicking the × on the error banner closes it."""
    page.goto(BASE_URL)
    page.locator("#login-button").click()
    error_container = page.locator("[data-test='error']")
    expect(error_container).to_be_visible()
    error_container.locator("button.error-button").click()
    expect(error_container).not_to_be_visible()


# ─────────────────────────── EDGE CASES ──────────────────────────

def test_login_username_with_leading_trailing_spaces(page: Page):
    """Username with surrounding spaces should NOT authenticate."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("  standard_user  ")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()
    expect(page).to_have_url(BASE_URL)


def test_login_password_case_sensitive(page: Page):
    """Password is case-sensitive; uppercase variant should fail."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("Secret_Sauce")
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()


def test_login_username_case_sensitive(page: Page):
    """Username is case-sensitive; uppercase variant should fail."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("Standard_User")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()


def test_login_sql_injection_in_username(page: Page):
    """SQL injection payload should not bypass login."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("' OR '1'='1")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()
    expect(page).to_have_url(BASE_URL)


def test_login_xss_in_username(page: Page):
    """XSS payload in username should not execute and should show error."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("<script>alert('xss')</script>")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()
    expect(page).to_have_url(BASE_URL)


def test_login_very_long_username(page: Page):
    """Extremely long username should not crash the page."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("a" * 500)
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()
    expect(page).to_have_url(BASE_URL)


def test_login_special_characters_in_username(page: Page):
    """Special characters in username should not bypass auth."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("!@#$%^&*()")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page.locator("[data-test='error']")).to_be_visible()


def test_back_button_after_login_does_not_expose_inventory(page: Page):
    """After logout, pressing back should not re-expose the inventory page."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill(VALID_PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")

    page.locator("#react-burger-menu-btn").click()
    page.get_by_role("link", name="Logout").click()
    expect(page).to_have_url(BASE_URL)

    page.go_back()
    # Should still be on login page (session invalidated)
    expect(page).to_have_url(BASE_URL)


def test_direct_inventory_url_without_login_redirects(page: Page):
    """Navigating directly to /inventory.html without a session → login page."""
    page.goto(f"{BASE_URL}inventory.html")
    expect(page).to_have_url(BASE_URL)


@pytest.mark.parametrize("username,password", [
    ("standard_user", VALID_PASSWORD),
    ("problem_user", VALID_PASSWORD),
    ("error_user", VALID_PASSWORD),
    ("visual_user", VALID_PASSWORD),
])
def test_all_valid_users_reach_inventory(page: Page, username: str, password: str):
    """Parametrized smoke check — all non-locked users land on inventory."""
    page.goto(BASE_URL)
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()
    expect(page).to_have_url(f"{BASE_URL}inventory.html")