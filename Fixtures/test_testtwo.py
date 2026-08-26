from playwright.sync_api import Page, expect


def test_two(setup:Page):
    setup.get_by_placeholder("Search").fill("Mac")
    setup.locator('//button[@class="btn btn-default btn-lg"]').click()
    expect(setup.get_by_alt_text("iMac")).to_be_visible()