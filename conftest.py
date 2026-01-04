import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope='function')
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://www.cricbuzz.com/")

        yield page

        context.close()
        browser.close()

@pytest.fixture(scope="function")
def page1():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(record_video_dir="videos/",viewport={"width":1280, "height": 720})
        page = context.new_page()
        page.goto("https://demoqa.com/alerts")
        page.wait_for_load_state("load")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_load_state("networkidle")
        yield page

        context.close()
        browser.close()