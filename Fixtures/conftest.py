import pytest
from playwright.sync_api import Page


@pytest.fixture()
def setup(page:Page):
    page.goto("https://tutorialsninja.com/demo/")
    yield page
    page.wait_for_timeout(3000)
    page.close()