from locators.login_locators import (
    LoginLocators
)

from utils.logger import log_step


class LoginPage:

    def __init__(
        self,
        page
    ):

        self.page = page

    def login(
        self,
        username,
        password
    ):

        log_step(
            "Opened Login Page"
        )

        self.page.locator(
            LoginLocators.USERNAME
        ).fill(
            username
        )

        log_step(
            "Entered Username"
        )

        self.page.locator(
            LoginLocators.PASSWORD
        ).fill(
            password
        )

        log_step(
            "Entered Password"
        )

        self.page.locator(
            LoginLocators.LOGIN_BUTTON
        ).click()

        log_step(
            "Clicked Login Button"
        )