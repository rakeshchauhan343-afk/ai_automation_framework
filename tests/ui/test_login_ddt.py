
import csv
import pytest


def get_test_data():

    data = []

    with open(
        "testdata/users.csv",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            data.append(
                (
                    row["username"],
                    row["password"],
                    row["expected_result"]
                )
            )

    return data


@pytest.mark.parametrize(
    "username,password,expected_result",
    get_test_data()
)
def test_login_ddt(
    page,
    config,
    username,
    password,
    expected_result
):

    page.goto(
        config["base_url"]
    )

    page.get_by_placeholder(
        "Username"
    ).fill(username)

    page.get_by_placeholder(
        "Password"
    ).fill(password)

    page.get_by_role(
        "button",
        name="Login"
    ).click()

    page.wait_for_timeout(
        3000
    )

    print(
        f"Testing -> {username} | {password}"
    )

    print(
        f"Expected -> {expected_result}"
    )

    print(
        f"Current URL -> {page.url}"
    )

    if expected_result == "Pass":

        assert (
            "dashboard"
            in page.url.lower()
        )

    else:

        assert (
            "login"
            in page.url.lower()
        )

