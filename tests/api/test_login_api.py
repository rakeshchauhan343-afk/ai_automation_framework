
import requests


def test_get_users_api():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    print(
        "Status Code:",
        response.status_code
    )

    print(
        "Response:",
        response.json()[0]
    )

    assert (
        response.status_code == 200
    )

