from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class DirMaintClaimBuzzPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Directory Locators
        self.dir_header = page.locator("h5", has_text="Directory")
        self.dir_emp_input = page.get_by_placeholder("Type for hints...")
        self.search_btn = page.get_by_role("button", name="Search")

        # Maintenance Locators
        self.maint_password_input = page.locator("input[type='password']")
        self.confirm_btn = page.get_by_role("button", name="Confirm")
        self.purge_header = page.locator("h6", has_text="Purge Employee Records")

        # Claim Locators
        self.claim_header = page.locator("h5", has_text="Employee Claims")

        # Buzz Locators
        self.buzz_textarea = page.get_by_placeholder("What's on your mind?")
        self.post_btn = page.get_by_role("button", name="Post", exact=True)

    def verify_directory_search(self, emp_hint: str):
        self.open_module("Directory")
        expect(self.dir_header).to_be_visible()
        self.dir_emp_input.press_sequentially(emp_hint, delay=150)
        self.page.wait_for_timeout(1500)
        self.search_btn.click()
        self.page.wait_for_timeout(1500)

    def access_maintenance_with_password(self, password: str):
        self.open_module("Maintenance")
        self.page.wait_for_timeout(1200)
        self.maint_password_input.press_sequentially(password, delay=150)
        self.page.wait_for_timeout(1000)
        self.confirm_btn.click()
        expect(self.purge_header).to_be_visible()
        self.page.wait_for_timeout(1500)

    def verify_claim_module(self):
        self.open_module("Claim")
        expect(self.claim_header).to_be_visible()
        self.page.wait_for_timeout(1500)

    def create_buzz_post(self, message: str):
        self.open_module("Buzz")
        self.page.wait_for_timeout(1500)
        self.buzz_textarea.press_sequentially(message, delay=120)
        self.page.wait_for_timeout(1000)
        self.post_btn.click()
        self.verify_toast("Successfully Saved")
        expect(self.page.get_by_text(message).first).to_be_visible()
        self.page.wait_for_timeout(1500)