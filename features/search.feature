Feature: GitHub Repository Search

  As a developer
  I want to search for repositories on GitHub
  So that I can find projects of interest

  Scenario: User can access GitHub homepage
    Given user is on GitHub homepage
    Then search box should be visible

  Scenario: User can see search box
    Given user is on GitHub homepage
    When user looks for search functionality
    Then search input should be visible
    And search input should be accessible

  Scenario: User can interact with search box
    Given user is on GitHub homepage
    When user clicks on search box
    Then search box should be focused
    And search box should accept input