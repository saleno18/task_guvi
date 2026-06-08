from playwright.sync_api import sync_playwright, TimeoutError
import pytest


class ZenPortal:

    def __init__(self, page):
        self.page = page

        # Replace these with actual locators from your portal
        self.user_field = "#username"
        self.pass_field = "#password"
        self.login_button = "#submit"
        self.logout_button = "#logout"

    def login(self, username, password):
        try:
            self.page.locator(self.user_field).wait_for(
                state="visible",
                timeout=5000
            )

            self.page.fill(self.user_field, username)
            self.page.fill(self.pass_field, password)
            self.page.click(self.login_button)

        except TimeoutError:
            pytest.fail("Login elements not found")

    def logout(self):
        try:
            self.page.locator(self.logout_button).wait_for(
                state="visible",
                timeout=5000
            )

            self.page.click(self.logout_button)

        except TimeoutError:
            pytest.fail("Logout button not found")


@pytest.fixture
def browser_page():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        # Replace with actual Zen Portal URL
        page.goto("https://v2.zenclass.in")

        yield page

        browser.close()


def test_successful_login(browser_page):

    portal = ZenPortal(browser_page)

    portal.login(
        "kirthisivam2504@gmail.com",
        "KirthiAj@123"
    )

    assert "login" not in browser_page.url.lower()


def test_unsuccessful_login(browser_page):

    portal = ZenPortal(browser_page)

    portal.login(
        "undefineduser",
        "password@123"
    )

    # Replace with actual error message locator
    assert browser_page.locator(".error-message").is_visible()


def test_validate_input_boxes(browser_page):

    portal = ZenPortal(browser_page)

    assert browser_page.locator(portal.user_field).is_visible()
    assert browser_page.locator(portal.pass_field).is_visible()

    assert browser_page.locator(portal.user_field).is_enabled()
    assert browser_page.locator(portal.pass_field).is_enabled()


def test_validate_submit_button(browser_page):

    portal = ZenPortal(browser_page)

    assert browser_page.locator(portal.login_button).is_visible()
    assert browser_page.locator(portal.login_button).is_enabled()


def test_logout_functionality(browser_page):

    portal = ZenPortal(browser_page)

    portal.login(
        "kirthisivam2504@gmail.com",
        "KirthiAj@123"
    )

    portal.logout()

    assert browser_page.locator(portal.user_field).is_visible()