import time

from playwright.sync_api import Page, expect


def test_loguser(page:Page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("anirudhrrr@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Anirudh@123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="View").first.click()
    page.get_by_text("Add to Cart").click()
    page.locator(".fa-shopping-cart").click()
    page.get_by_role("button", name="Checkout").click()
    page.locator(".title:has-text('CVV Code') + input").fill("544")
    page.get_by_role("combobox").nth(0).select_option("03")
    page.get_by_role("combobox").nth(1).select_option("19")
    page.locator(".title:has-text('Name on Card') + input").fill("anirudh")
    page.get_by_role("textbox", name="Select Country").type('india')
    page.get_by_text("India", exact=True).click()
    page.get_by_text("Place Order").click()
    expect(page.get_by_text("Thankyou for the order.")).to_be_visible()
    page.wait_for_timeout(3000)


