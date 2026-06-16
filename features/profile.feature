Feature: GitHub User Profile

  As a GitHub user
  I want to access my profile
  So that I can manage my account

  Scenario: User can navigate to GitHub
    Given user navigates to GitHub
    Then user should be on GitHub website
    And page title should contain GitHub

  Scenario: User can verify GitHub page loads
    Given user is on GitHub website
    When user waits for page to load
    Then GitHub page should be accessible
    And page should have correct domain