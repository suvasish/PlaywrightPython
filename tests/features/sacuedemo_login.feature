Feature: Sauce lab login

  Scenario Outline: Login to Sauce lab demo site
    Given I am on the sauce lab site
    When I enter valid <username> and <password>
    And I click on the login button
    Then I am logged in successfully and taken to the inventory page
    Examples:
      | username      | password     |
      | standard_user | secret_sauce |
      | non_standard_user | secret_sauce |
