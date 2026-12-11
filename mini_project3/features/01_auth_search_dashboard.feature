Feature: OrangeHRM Sidebar Search and Dashboard Verification

  Background:
    Given I am logged into OrangeHRM as Admin

  Scenario: Verify Sidebar Menu Search with Valid and Invalid Keywords
    When I search for "Recruit" in the sidebar menu
    Then only "Recruitment" module should be visible
    When I search for "Leavepay" in the sidebar menu
    Then no modules should be visible in the sidebar

  Scenario: Verify Main Dashboard Widgets are Displayed
    Then I should see the "Dashboard" header
    And I should see the "Time at Work" widget
    And I should see the "Quick Launch" widget

  Scenario: Verify Intentional Failure Capture on Wrong Header
    Then I should see the "Hello" header