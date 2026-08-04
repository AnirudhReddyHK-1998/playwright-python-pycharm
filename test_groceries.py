import time

from playwright.sync_api import Page, expect


def test_groceries(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
    brocolli = page.locator("div.product").filter(has_text="Brocolli - 1 kg")
    brocolli.get_by_role("link", name="+").click()
    brocolli.get_by_role("button", name="ADD TO CART").click()
    cart = page.locator(".cart-icon")
    cart.get_by_role("img", name="Cart").click()
    page.get_by_role("button", name="PROCEED TO CHECKOUT").click()
    page.get_by_role("button", name="Place Order").click()
    page.get_by_role("combobox").select_option("India")
    page.get_by_role("checkbox").check()
    page.get_by_role("button", name="Proceed").click()
    expect(page.get_by_text("Thank you")).to_be_visible()

    #Thank you, your order has been placed successfully You'll be redirected to Home page shortly!!
    time.sleep(5)

