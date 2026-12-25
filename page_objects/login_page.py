import time

class LoginPage:

    def __init__(self, page):
        self.page = page
        self.username = page.locator("[name='username']")
        self.password = page.locator("[name='pwd']")
        self.login_button = page.locator("[value*='Login now']")
        self.logout_button = page.locator("a[href*='logout']")

    def login_to_application(self, username, password):
        self.page.goto("http://127.0.0.1/login.do")
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        if self.logout_button.is_visible():
            return True
        return False

    def logout_from_application(self):
        self.logout_button.click()
        if self.username.is_visible():
            return True
        return False