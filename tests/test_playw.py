import re
import time

from playwright.sync_api import Page, expect, Playwright


# Test sites -
# https://the-internet.herokuapp.com/
# https://demoqa.com/automation-practice-form

def test_page_have_url(page: Page):
    # page fixture defaults to the followings - if we need any customisation we need to follow the second example
    # chromium engine
    # single context/session
    # and headless mode
    page.goto("https://playwright.dev/python/")
    expect(page).to_have_url("https://playwright.dev/python/")


def test_with_more_control(playwright: Playwright):
    # Browser engine
    browser = playwright.chromium.launch(headless=False)
    # Opening a new incognito window
    context = browser.new_context()
    # Opening a page/tab in that incognito window
    page = context.new_page()
    # Typing an url and visiting that site in that tab
    page.goto("https://playwright.dev/python/")

def test_locators(page: Page):
    page.goto("https://demoqa.com/")
    expect(page).to_have_title("demosite")
    page.get_by_role("link", name="Widgets").click()
    expect(page).to_have_url(re.compile(r".*widgets.*"))


def test_dropdown(page: Page):
    page.goto("https://the-internet.herokuapp.com/dropdown")
    # Verify page contains - "Dropdown List"
    expect(page.get_by_role("heading", name="Dropdown List")).to_be_visible()
    # Then select an option
    page.get_by_role("combobox").select_option("2")

def test_dropdown_in_firefox(playwright: Playwright):
    ff_engine = playwright.firefox.launch(headless=False)
    context = ff_engine.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/dropdown")
    # Verify page contains - "Dropdown List"
    expect(page.get_by_role("heading", name="Dropdown List")).to_be_visible()
    # Then select an option
    page.get_by_role("combobox").select_option("2")
    time.sleep(3)

def test_form_submission(page: Page):
    page.goto("https://demoqa.com/automation-practice-form")
    expect(page.get_by_role("heading", name="Student Registration Form")).to_be_visible()
    page.locator("#firstName").fill("Suvasish")
    page.locator("#lastName").fill("Sarker")
    page.locator("#userEmail").fill("onlysarker@gmail.com")

    # Working with radio button options
    # Using ID locator
    page.locator("#gender-radio-1").check()
    # Getting by label
    page.get_by_label("Other").check()
    page.get_by_role("radio", name="Female").check()
    gender_radio_op2 = page.get_by_role("radio", name="Female")
    gender_radio_op2.click()
    expect(gender_radio_op2).to_be_checked()
    time.sleep(3)

def test_child_window(page: Page):
    page.goto("https://the-internet.herokuapp.com/")
    expect(page.get_by_role("heading", name="Welcome to the-internet")).to_be_visible()
    page.get_by_role("link", name="Multiple Windows").click()
    expect(page.get_by_role("heading", name="Opening a new window")).to_be_visible()
    with page.expect_popup() as new_window:
        page.get_by_role("link", name="Click Here").click()

    new_page = new_window.value
    expect(new_page.get_by_role("heading", name="New Window")).to_be_visible()

    time.sleep(3)

def test_alerts(page: Page):
    page.goto("https://the-internet.herokuapp.com/")
    expect(page.get_by_role("heading", name="Welcome to the-internet")).to_be_visible()
    page.get_by_role("link", name="JavaScript Alerts").click()
    expect(page.get_by_role("heading", name="JavaScript Alerts")).to_be_visible()

    # Handling js alert
    # Register handler before click
    # page.on("dialog", lambda dialog: dialog.accept())
    # page.get_by_role("button", name="Click for JS Alert").click()

    # Handle Click JS Confirm
    # page.get_by_role("button", name="Click for JS Confirm").click()

    page.on("dialog", lambda dialog: dialog.accept("Suvasish"))
    page.get_by_role("button", name="Click for JS Prompt").click()


    # expect(page.locator("#result")).to_have_text(re.compile(r".*Suvasish.*"))
    expect(page.locator("#result")).to_contain_text("Suvasish")
    time.sleep(3)


def test_frames(page: Page):
    page.goto("https://the-internet.herokuapp.com/frames")
    expect(page.get_by_role("heading", name="Frames")).to_be_visible()
    page.get_by_role("heading", name="Frames").click()
    frame = page.frame_locator("#mce_0_ifr")
    frame.get_by_role("paragraph", name="Your content goes here.")

def test_hover(page: Page):
    page.goto("https://the-internet.herokuapp.com/hovers")
    figures = page.locator(".figure")

    for i in range(figures.count()):
        figure = figures.nth(i)
        figure.hover()

        # Get name
        name = figure.locator("h5").text_content().strip()
        print(f"Name : {name}")

        # Click on profile link
        # figure.get_by_role("link", name="View profile").click()





def test_tables (page: Page):
    # Find how much does jdoe@hotmail.com has in due
    page.goto("https://the-internet.herokuapp.com/tables")
    expect(page.get_by_role("heading", name="Data Tables")).to_be_visible()

    # Finding "Due" column's position
    table = page.locator("#table1")
    column_headers = table.locator(".header")
    # print("Count ", column_headers.count())
    column_no = -1
    for i in range(column_headers.count()):
        if column_headers.nth(i).text_content() == "Due":
            column_no = i
            print(f"Due column positon: {column_no}")
            break

    # Scan through the column_headers for that email address then get the value for "Due" column value
    expected_row = page.locator("tbody tr").filter(has_text="jdoe@hotmail.com")
    row_data = expected_row.locator("td")
    due_amount = row_data.nth(column_no).text_content()
    print(f"Due amount {due_amount}")



