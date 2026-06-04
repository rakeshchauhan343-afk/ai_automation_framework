
from jira import JIRA
import os
from dotenv import load_dotenv

load_dotenv()


def get_jira_client():

    return JIRA(
        server=os.getenv("JIRA_URL"),
        basic_auth=(
            os.getenv("JIRA_EMAIL"),
            os.getenv("JIRA_TOKEN")
        ),
        validate=False
    )


def create_bug(
    summary,
    description,
    screenshot_path=None
):

    try:

        jira = get_jira_client()

        issue_dict = {

            "project": {
                "key": "SCRUM"
            },

            "summary": summary,

            "description": description,

            "issuetype": {
                "name": "Story"
            }
        }

        issue = jira.create_issue(
            fields=issue_dict
        )

        if (
            screenshot_path
            and os.path.exists(
                screenshot_path
            )
        ):

            jira.add_attachment(
                issue=issue.key,
                attachment=screenshot_path
            )

            print(
                f"Screenshot Attached: {screenshot_path}"
            )

        print(
            f"Jira Ticket Created : {issue.key}"
        )

        print(
            f"{os.getenv('JIRA_URL')}/browse/{issue.key}"
        )

    except Exception as e:

        print("JIRA ERROR")
        print(e)

