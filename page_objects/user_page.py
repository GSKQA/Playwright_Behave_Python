import time

class UserPage:

    def __init__(self, page):
        self.page = page
        self.user_link = page.get_by_role("link", name="Users")
        self.add_new_user = page.locator("input[value='Add New User']")
        self.username = page.locator("[name='username']")
        self.password = page.locator("[name='passwordText']")
        self.password_text_retype = page.locator("[name='passwordTextRetype']")
        self.first_name = page.locator("[name='firstName']")
        self.last_name = page.locator("[name='lastName']")
        self.create_button = page.locator("[value*='Create User']")

    def create_user(self, username, password, first_name, last_name):
        time.sleep(2)  # Wait for the page to load completely

        try:
            if self.user_link.is_visible():
                self.user_link.click()
                self.add_new_user.click()
            else:
                self.add_new_user.click()

            self.username.fill(username)
            self.password.fill(password)
            self.password_text_retype.fill(password)
            time.sleep(2)  # Added a small delay to ensure the password fields are populated before proceeding
            self.first_name.fill(first_name)
            self.last_name.fill(last_name)
            self.create_button.click()
        except Exception as e:
            print(f"An error occurred: {e}")
            raise RuntimeError("Failed to create user") from e
