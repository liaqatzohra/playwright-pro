Feature: GitHub User Login

  As a GitHub user
  I want to log in to my account
  So that I can access my repositories and profile

  Scenario: User visits login page
    Given user is on GitHub login page
    Then user should see login form

  Scenario: User can access login page
    Given user navigates to login
    When user waits for page to load
    Then login page should be accessible

  Scenario: Login page has all required fields
    Given user is on GitHub login page
    When user checks form elements
    Then username field should exist
    And password field should exist
    And login button should exist