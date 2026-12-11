from playwright.sync_api import Page
from pages.base_page import BasePage

class PimPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.add_btn = page.get_by_role("button", name="Add")
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.save_btn = page.get_by_role("button", name="Save")
        self.emp_name_search = page.locator(".oxd-input-group", has_text="Employee Name").locator("input")
        self.search_btn = page.get_by_role("button", name="Search")
        self.delete_icon = page.locator(".bi-trash").first
        self.confirm_delete_btn = page.get_by_role("button", name="Yes, Delete")

    def add_employee(self, first_name: str, last_name: str):
        self.open_module("PIM")
        self.add_btn.click()
        self.page.wait_for_timeout(1500)
        self.first_name_input.press_sequentially(first_name, delay=150)
        self.last_name_input.press_sequentially(last_name, delay=150)
        self.page.wait_for_timeout(1000)
        self.save_btn.click()
        self.verify_toast("Successfully Saved")

    def search_and_delete_employee(self, full_name: str):
        self.open_module("PIM")
        self.emp_name_search.press_sequentially(full_name, delay=150)
        self.page.wait_for_timeout(1500)
        self.search_btn.click()
        self.page.wait_for_timeout(2000)
        self.delete_icon.click()
        self.page.wait_for_timeout(1000)
        self.confirm_delete_btn.click()
        self.verify_toast("Successfully Deleted")