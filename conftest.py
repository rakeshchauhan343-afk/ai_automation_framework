
import pytest
from playwright.sync_api import sync_playwright

from jira_integration.jira_client import create_bug
from ai_agents.jira_agent import generate_ai_steps
from config.config_reader import load_config
from utils.screenshot import take_screenshot


def pytest_addoption(parser):

    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment: qa/stage/prod"
    )


@pytest.fixture(scope="session")
def config(request):

    env = request.config.getoption("--env")

    return load_config(env)


@pytest.fixture(scope="function")
def page(config):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        page.goto(
            config["base_url"]
        )

        yield page

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        screenshot_path = "Not Captured"

        page = item.funcargs.get(
            "page",
            None
        )

        current_url = "N/A"

        if page:

            try:

                current_url = page.url

                screenshot_path = take_screenshot(
                    page
                )

                print(
                    f"Screenshot Saved: {screenshot_path}"
                )

            except Exception as e:

                print(
                    f"Screenshot Error: {e}"
                )

        steps = generate_ai_steps()

        error_message = (
            str(report.longrepr).splitlines()[-1]
            if report.longrepr
            else "Unknown Error"
        )

        description = f"""
Environment:
{item.config.getoption("--env").upper()}

Test Name:
{item.name}

--------------------------------

Steps To Reproduce:

{steps}

--------------------------------

Expected Result:

User should be redirected to Dashboard after successful login.

--------------------------------

Actual Result:

User remained on Login page.

--------------------------------

Error Details:

{error_message}

--------------------------------

Current URL:

{current_url}

--------------------------------

Screenshot:

{screenshot_path}

--------------------------------

Framework:

Playwright + Pytest
"""

        
        create_bug(
            summary=f"[{item.config.getoption('--env').upper()}][Playwright] {item.name} Failed",
            description=description,
            screenshot_path=screenshot_path
        )



