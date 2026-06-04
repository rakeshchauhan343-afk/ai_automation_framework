import os
from datetime import datetime


def take_screenshot(page):

    os.makedirs(
        "screenshots",
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    screenshot_path = (
        f"screenshots/failure_{timestamp}.png"
    )

    page.screenshot(
        path=screenshot_path,
        full_page=True
    )

    return screenshot_path