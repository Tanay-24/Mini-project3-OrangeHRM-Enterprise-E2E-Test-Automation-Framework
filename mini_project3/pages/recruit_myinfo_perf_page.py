from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class RecruitMyInfoPerfPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Recruitment Locators
        self.add_candidate_btn = page.get_by_role("button", name="Add")
        self.cand_first_name = page.get_by_placeholder("First Name")
        self.cand_last_name = page.get_by_placeholder("Last Name")
        self.cand_email = page.locator(".oxd-input-group", has_text="Email").locator("input")
        self.save_btn = page.get_by_role("button", name="Save")

        # My Info Locators
        self.myinfo_header = page.locator("h6", has_text="Personal Details")
        self.driver_license_input = page.locator(".oxd-input-group", has_text="Driver's License Number").locator("input")
        self.myinfo_save_btn = page.locator("form").first.get_by_role("button", name="Save")

        # Performance Locators
        self.perf_header = page.locator("h5", has_text="Employee Reviews")

    def add_recruitment_candidate(self, fname: str, lname: str, email: str):
        self.open_module("Recruitment")
        self.add_candidate_btn.click()
        self.page.wait_for_timeout(1500)
        self.cand_first_name.press_sequentially(fname, delay=150)
        self.cand_last_name.press_sequentially(lname, delay=150)
        self.cand_email.press_sequentially(email, delay=150)
        self.page.wait_for_timeout(1000)
        self.save_btn.click()
        self.verify_toast("Successfully Saved")

    def update_my_info_license(self, license_no: str):
        self.open_module("My Info")
        expect(self.myinfo_header).to_be_visible()
        self.page.wait_for_timeout(1500)
        self.driver_license_input.click()
        self.driver_license_input.fill("")
        self.driver_license_input.press_sequentially(license_no, delay=150)
        self.page.wait_for_timeout(1000)
        self.myinfo_save_btn.click()
        self.verify_toast("Successfully Updated")

    def verify_performance_module(self):
        self.open_module("Performance")
        expect(self.perf_header).to_be_visible()
        self.page.wait_for_timeout(1500)