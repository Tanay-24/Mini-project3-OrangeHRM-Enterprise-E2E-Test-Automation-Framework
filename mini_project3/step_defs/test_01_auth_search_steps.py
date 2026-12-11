from pytest_bdd import scenarios, when, then, parsers
from playwright.sync_api import expect
from pages.base_page import BasePage

scenarios("../features/01_auth_search_dashboard.feature")

@when(parsers.parse('I search for "{keyword}" in the sidebar menu'))
def search_sidebar(page, keyword):
    base = BasePage(page)
    base.search_menu(keyword)

@then(parsers.parse('only "{module_name}" module should be visible'))
def verify_single_module(page, module_name):
    base = BasePage(page)
    expect(base.sidebar_items).to_have_count(1)
    expect(base.sidebar_items).to_have_text(module_name)
    page.wait_for_timeout(1500)

@then("no modules should be visible in the sidebar")
def verify_no_modules(page):
    base = BasePage(page)
    expect(base.sidebar_items).to_have_count(0)
    page.wait_for_timeout(1500)

@then(parsers.parse('I should see the "{header_text}" header'))
def verify_header(page, header_text):
    expect(page.locator(".oxd-topbar-header-breadcrumb-module")).to_have_text(header_text)
    page.wait_for_timeout(1200)

@then(parsers.parse('I should see the "{widget_name}" widget'))
def verify_widget(page, widget_name):
    widget = page.get_by_text(widget_name)
    widget.scroll_into_view_if_needed()
    expect(widget).to_be_visible()
    page.wait_for_timeout(1200)

@then(parsers.parse('I should see the "{header_text}" header'))
def verify_header(page, header_text):
    expect(page.locator(".oxd-topbar-header-breadcrumb-module")).to_have_text(header_text, timeout=3000)
    page.wait_for_timeout(1200)