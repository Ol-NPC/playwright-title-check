URL = "https://playwright.dev/"
EXPECTED_TITLE = "Fast and reliable end-to-end testing for modern web apps | Playwright"


def test_playwright_dev_title(page):
    page.goto(URL, wait_until="domcontentloaded")
    actual_title = page.title()

    assert actual_title == EXPECTED_TITLE, (
        "Заголовок страницы не совпадает с ожидаемым.\n"
        f"URL: {URL}\n"
        f"Ожидалось: {EXPECTED_TITLE}\n"
        f"Фактически: {actual_title}\n"
    )