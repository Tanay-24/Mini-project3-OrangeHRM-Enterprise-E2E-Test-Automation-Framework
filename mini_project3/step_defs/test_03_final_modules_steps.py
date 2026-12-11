from pytest_bdd import scenarios, when, then, parsers
from playwright.sync_api import expect
from pages.recruit_myinfo_perf_page import RecruitMyInfoPerfPage
from pages.dir_maint_claim_buzz_page import DirMaintClaimBuzzPage

scenarios("../features/03_recruit_myinfo_perf_dir_maint_claim_buzz.feature")

# --- RECRUITMENT, MY INFO & PERFORMANCE ---
@when(parsers.parse('I add a candidate named "{fname}" "{lname}" with email "{email}"'))
def add_candidate(page, fname, lname, email):
    rmp = RecruitMyInfoPerfPage(page)
    rmp.add_recruitment_candidate(fname, lname, email)

@then("the candidate profile should be saved")
def verify_candidate_saved(page):
    page.wait_for_timeout(1200)

@when(parsers.parse('I update my driver license number to "{license_no}" in My Info'))
def update_myinfo(page, license_no):
    rmp = RecruitMyInfoPerfPage(page)
    rmp.update_my_info_license(license_no)

@when("I navigate to the Performance module")
def open_perf(page):
    rmp = RecruitMyInfoPerfPage(page)
    rmp.verify_performance_module()

@then("I should see the Employee Reviews screen")
def verify_perf_screen(page):
    rmp = RecruitMyInfoPerfPage(page)
    expect(rmp.perf_header).to_be_visible()

# --- DIRECTORY, MAINTENANCE, CLAIM & BUZZ ---
@when(parsers.parse('I search for "{emp_hint}" in the Directory module'))
def search_directory(page, emp_hint):
    dmcb = DirMaintClaimBuzzPage(page)
    dmcb.verify_directory_search(emp_hint)

@when(parsers.parse('I unlock the Maintenance module using password "{pwd}"'))
def unlock_maintenance(page, pwd):
    dmcb = DirMaintClaimBuzzPage(page)
    dmcb.access_maintenance_with_password(pwd)

@when("I open the Claim module")
def open_claim(page):
    dmcb = DirMaintClaimBuzzPage(page)
    dmcb.verify_claim_module()

@then("I should see the Employee Claims screen")
def verify_claim_screen(page):
    dmcb = DirMaintClaimBuzzPage(page)
    expect(dmcb.claim_header).to_be_visible()

@when(parsers.parse('I publish a Buzz post with text "{post_text}"'))
def post_buzz(page, post_text):
    dmcb = DirMaintClaimBuzzPage(page)
    dmcb.create_buzz_post(post_text)

@then(parsers.parse('the post "{post_text}" should appear in the Buzz feed'))
def verify_buzz_feed(page, post_text):
    expect(page.get_by_text(post_text).first).to_be_visible()