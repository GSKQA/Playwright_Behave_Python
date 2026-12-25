Feature: User functionality

  Scenario: Create multiple users

    Given user login to the application

    When user creates multiple users
      | user_name |
      | TestUTY_Tes  |
      | US_1         |
      | US_2         |

    Then logout_from_application
