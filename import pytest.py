import pytest
from playwright.sync_api import sync_playwright

from jira_integration.jira_client import create_bug
from ai_agents.jira_agent import generate_ai_steps


@pytest.fixture(scope="function")
def page():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        yield page

        browser.close()


def pytest_exception_interact(node, call, report):

    print("PYTEST HOOK TRIGGERED")

    if report.failed:

        error_message = str(call.excinfo.value)

        description = f"""
Steps To Reproduce:

{generate_ai_steps()}

--------------------------------

Error:

{error_message}
"""

        create_bug(
            summary="Automation Failure",
            description=description
        )