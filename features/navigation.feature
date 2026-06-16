Feature: GitHub Navigation

  As a user
  I want to navigate through GitHub
  So that I can access different features

  Scenario: User can navigate to login
    Given user is on GitHub homepage
    When user navigates to login page
    Then user should be on login page
    And URL should contain login path

  Scenario: GitHub logo is visible
    Given user is on GitHub homepage
    Then GitHub page should load successfully
    And page should be accessible