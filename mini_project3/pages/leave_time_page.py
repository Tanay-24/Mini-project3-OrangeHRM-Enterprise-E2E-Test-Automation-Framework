from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class LeaveTimePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.leave_list_header = page.locator("h5", has_text="Leave List")
        self.timesheet_header = page.locator("h6", has_text="Select Employee")

    def open_and_verify_leave(self):
        self.open_module("Leave")
        expect(self.leave_list_header).to_be_visible()
        self.page.wait_for_timeout(1500)

    def open_and_verify_time(self):
        self.open_module("Time")
        expect(self.timesheet_header).to_be_visible()
        self.page.wait_for_timeout(1500)