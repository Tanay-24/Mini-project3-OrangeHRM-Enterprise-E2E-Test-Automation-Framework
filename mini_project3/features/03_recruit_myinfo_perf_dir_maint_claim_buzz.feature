Feature: Recruitment, My Info, Performance, Directory, Maintenance, Claim and Buzz Modules Verification

  Background:
    Given I am logged into OrangeHRM as Admin

  Scenario: Add Candidate in Recruitment Module
    When I add a candidate named "Rohan" "Patil" with email "rohan.qa@example.com"
    Then the candidate profile should be saved

  Scenario: Update Personal Details in My Info and Verify Performance
    When I update my driver license number to "MH01-202699" in My Info
    And I navigate to the Performance module
    Then I should see the Employee Reviews screen

  Scenario: Verify Directory, Maintenance Authentication and Claim Modules
    When I search for "Peter" in the Directory module
    And I unlock the Maintenance module using password "admin123"
    And I open the Claim module
    Then I should see the Employee Claims screen

  Scenario: Create and Verify a New Post in Buzz Newsfeed
    When I publish a Buzz post with text "Automated E2E Suite Executed Successfully!"
    Then the post "Automated E2E Suite Executed Successfully!" should appear in the Buzz feed