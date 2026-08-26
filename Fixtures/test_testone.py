import pytest
from playwright.sync_api import Page, expect


def test_one(setup:Page):
    setup.get_by_placeholder("Search").fill("HP")
    setup.locator('//button[@class="btn btn-default btn-lg"]').click()
    expect(setup.get_by_alt_text("HP LP3065")).to_be_visible()


