Feature: Order Verification

  Scenario Outline: Verify order message is displayed successfully
    Given the user launches the application
    When the user logs in with <username> and <password>
    And the user navigates to the Orders page
    And the user selects an order ID
    Then the order message should be displayed successfully
    Examples:
      | username             | password    |
      | anirudhrrr@gmail.com | Anirudh@123 |
