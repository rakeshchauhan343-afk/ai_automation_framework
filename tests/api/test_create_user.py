import requests


def test_create_user():

    payload = {
        "title": "Test Post",
        "body": "API Automation",
        "userId": 1
    }

    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json=payload
    )

    print(response.json())

    assert response.status_code == 201