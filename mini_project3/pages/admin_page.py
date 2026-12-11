from playwright.sync_api import Page
from pages.base_page import BasePage

class AdminPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_search_input = page.locator(".oxd-input-group", has_text="Username").locator("input")
        self.search_btn = page.get_by_role("button", name="Search")
        self.records_found_text = page.locator(".oxd-text--span", has_text="Record")

    def search_system_user(self, username: str):
        self.open_module("Admin")
        self.username_search_input.press_sequentially(username, delay=150)
        self.page.wait_for_timeout(1000)
        self.search_btn.click()
        self.page.wait_for_timeout(2000)