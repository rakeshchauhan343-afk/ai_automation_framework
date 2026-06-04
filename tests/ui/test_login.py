import allure

from pages.login_page import (
    LoginPage
)

from pages.dashboard_page import (
    DashboardPage
)


@allure.feature("Login")
@allure.story("Valid Login")
@allure.severity(
    allure.severity_level.CRITICAL
)
def test_login(page, config):

    login_page = LoginPage(
        page
    )

    dashboard_page = (
        DashboardPage(
            page
        )
    )

    with allure.step(
        "Open Login Page"
    ):

        page.goto(
            config["base_url"]
        )

        page.wait_for_load_state(
            "networkidle"
        )

    with allure.step(
        "Perform Login"
    ):

        login_page.login(
            config["username"],
            config["password"]
        )

    with allure.step(
        "Verify Dashboard"
    ):

        page.wait_for_timeout(
            5000
        )

        print(
            "Current URL:",
            page.url
        )

        dashboard_page.verify_dashboard_loaded()