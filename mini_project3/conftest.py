import os
import pytest
from playwright.sync_api import sync_playwright
from pytest_bdd import given

# मुख्य फोल्डरचा अचूक पत्ता (Path) मिळवणे जेणेकरून कुठूनही रन केले तरी इथेच सेव्ह होईल
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_DIR = os.path.join(BASE_DIR, "videos")
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")

os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

@pytest.fixture(scope="function")
def page(request):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1200)
        context = browser.new_context(
            viewport={"width": 1366, "height": 768},
            record_video_dir=VIDEO_DIR,
            record_video_size={"width": 1366, "height": 768}
        )
        page = context.new_page()
        page.set_default_timeout(15000)

        yield page

        # १. टेस्ट पूर्ण झाल्यावर (Pass किंवा Fail) स्क्रीनशॉट घेणे
        clean_name = request.node.name.replace("[", "_").replace("]", "").replace("/", "_")
        screenshot_path = os.path.join(SCREENSHOT_DIR, f"{clean_name}.png")
        page.screenshot(path=screenshot_path, full_page=True)

        # २. व्हिडिओचा पत्ता आधीच सेव्ह करून ठेवणे आणि नंतर context बंद करणे
        video_path = page.video.path() if page.video else None
        context.close()  # ही ओळ व्हिडिओ फाईल डिस्कवर सेव्ह करते
        browser.close()

        # ३. व्हिडिओ फाईलला टेस्टचे स्वच्छ नाव देणे
        if video_path and os.path.exists(video_path):
            final_video = os.path.join(VIDEO_DIR, f"{clean_name}.webm")
            if os.path.exists(final_video):
                os.remove(final_video)
            os.rename(video_path, final_video)

@given("I am logged into OrangeHRM as Admin")
def login_as_admin(page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/dashboard/index")
    page.wait_for_timeout(1500)