from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.sidebar_search = page.get_by_placeholder("Search")
        self.sidebar_items = page.locator(".oxd-main-menu-item")
        self.toast_message = page.locator(".oxd-toast-content-text").last
        self.page_header = page.locator(".oxd-topbar-header-breadcrumb-module")

    def search_menu(self, keyword: str):
        self.sidebar_search.click()
        self.sidebar_search.fill("")  # जुना टेक्स्ट साफ करणे
        self.page.wait_for_timeout(800)
        # अक्षरशः माणसासारखे एक-एक अक्षर सावकाश टाईप करणे (delay=200ms)
        self.sidebar_search.press_sequentially(keyword, delay=200)
        self.page.wait_for_timeout(1500)  # निकाल स्पष्ट दिसण्यासाठी १.५ सेकंद थांबणे

    def open_module(self, module_name: str):
        self.page.locator(".oxd-main-menu-item-wrapper", has_text=module_name).click()
        self.page.wait_for_timeout(1500)

    def verify_toast(self, text: str):
        expect(self.toast_message).to_contain_text(text)
        self.page.wait_for_timeout(1500)