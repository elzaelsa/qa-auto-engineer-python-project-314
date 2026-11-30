import os


TEST_USERNAME = "testuser"
TEST_PASSWORD = "testpassword"


def base_url():
    url = os.getenv("APP_BASE_URL")

    if not url:
        raise RuntimeError(
            "Не задана переменная окружения APP_BASE_URL"
        )

    return url.rstrip("/")