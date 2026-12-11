from pytest_bdd import scenarios, when, then, parsers
from playwright.sync_api import expect
from pages.admin_page import AdminPage
from pages.pim_page import PimPage
from pages.leave_time_page import LeaveTimePage

scenarios("../features/02_admin_pim_leave_time.feature")

# --- ADMIN STEPS ---
@when(parsers.parse('I navigate to Admin and search for user "{username}"'))
def search_admin_user(page, username):
    admin_pg = AdminPage(page)
    admin_pg.search_system_user(username)

@then("I should see matching user records in the Admin table")
def verify_admin_records(page):
    admin_pg = AdminPage(page)
    expect(admin_pg.records_found_text).to_be_visible()
    page.wait_for_timeout(1500)

# --- PIM STEPS ---
@when(parsers.parse('I add a new employee with first name "{fname}" and last name "{lname}"'))
def add_new_emp(page, fname, lname):
    pim_pg = PimPage(page)
    pim_pg.add_employee(fname, lname)

@when(parsers.parse('I search and delete the employee "{fullname}"'))
def delete_emp(page, fullname):
    pim_pg = PimPage(page)
    pim_pg.search_and_delete_employee(fullname)

@then("the employee should be removed successfully")
def verify_emp_deleted(page):
    page.wait_for_timeout(1500)

# --- LEAVE & TIME STEPS ---
@when("I open the Leave module")
def open_leave(page):
    lt_pg = LeaveTimePage(page)
    lt_pg.open_and_verify_leave()

@then("I should see the Leave List screen")
def verify_leave_screen(page):
    lt_pg = LeaveTimePage(page)
    expect(lt_pg.leave_list_header).to_be_visible()

@when("I open the Time module")
def open_time(page):
    lt_pg = LeaveTimePage(page)
    lt_pg.open_and_verify_time()

@then("I should see the Employee Timesheet screen")
def verify_time_screen(page):
    lt_pg = LeaveTimePage(page)
    expect(lt_pg.timesheet_header).to_be_visible()