# OrangeHRM Enterprise E2E Test Automation Framework

A scalable, Behavior-Driven Development (BDD) end-to-end test automation framework built with **Playwright (Python)**, **Pytest-BDD**, and the **Page Object Model (POM)** design pattern. It automates complete business workflows across all **13 core modules** of the OrangeHRM enterprise application with automated HD video recording, full-page screenshot capture, and self-contained HTML reporting.

---

## Key Architecture & Features

* **13-Module Full-Stack UI Coverage:** Automates end-to-end workflows across Authentication, Sidebar Search, Dashboard, Admin, PIM (Employee CRUD), Leave, Time, Recruitment, My Info, Performance, Directory, Maintenance (secondary auth), Claim, and Buzz.
* **Page Object Model (POM):** Strictly separates UI locators and page actions (`pages/`) from Gherkin feature files (`features/`) and Python step definitions (`step_defs/`), inheriting shared navigation and toast-validation helpers from `BasePage`.
* **Cucumber BDD Integration:** Uses human-readable Gherkin `.feature` scenarios via `pytest-bdd` so business stakeholders and QA teams share a single source of truth.
* **Automated Execution Evidence:** Configured via Pytest hooks and fixtures in `conftest.py` to capture `.webm` video recordings and full-page `.png` screenshots for every test run, named dynamically after each scenario.
* **Observable Execution Pacing:** Implements controlled action delays (`slow_mo`) and sequential character entry (`press_sequentially`) to handle dynamic SPA rendering reliably and produce clear visual audit trails.

---

## Project Structure

```text
orangehrm-playwright-bdd-framework/
├── features/                                              # Gherkin BDD feature files
│   ├── 01_auth_search_dashboard.feature
│   ├── 02_admin_pim_leave_time.feature
│   └── 03_recruit_myinfo_perf_dir_maint_claim_buzz.feature
├── pages/                                                 # Page Object Model (POM) classes
│   ├── base_page.py
│   ├── admin_page.py
│   ├── pim_page.py
│   ├── leave_time_page.py
│   ├── recruit_myinfo_perf_page.py
│   └── dir_maint_claim_buzz_page.py
├── step_defs/                                             # Pytest-BDD step implementations
│   ├── test_01_auth_search_steps.py
│   ├── test_02_admin_pim_leave_time_steps.py
│   └── test_03_final_modules_steps.py
├── videos/                                                # Auto-generated scenario video recordings
├── screenshots/                                           # Auto-generated full-page screenshots
├── conftest.py                                            # Playwright browser lifecycle, hooks & shared steps
├── pytest.ini                                             # Pytest CLI flags and HTML report configuration
└── requirements.txt                                       # Project dependencies
