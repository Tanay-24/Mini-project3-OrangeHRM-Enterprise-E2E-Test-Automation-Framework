Feature: Admin, PIM, Leave and Time Modules End-to-End Verification

  Background:
    Given I am logged into OrangeHRM as Admin

  Scenario: Search System User in Admin Module
    When I navigate to Admin and search for user "Admin"
    Then I should see matching user records in the Admin table

  Scenario: Create and Delete Employee in PIM Module
    When I add a new employee with first name "TanayAuto" and last name "Tester"
    And I search and delete the employee "TanayAuto Tester"
    Then the employee should be removed successfully

  Scenario: Verify Leave and Time Modules Navigation
    When I open the Leave module
    Then I should see the Leave List screen
    When I open the Time module
    Then I should see the Employee Timesheet screen