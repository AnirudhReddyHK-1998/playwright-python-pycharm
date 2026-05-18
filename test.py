import time

from playwright.sync_api import Playwright, expect

from test_classwebapi import webapi


def test_e2ewebapi(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    apitest = webapi()
    orderid = apitest.order(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("anirudhrrr@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Anirudh@123")
    page.get_by_role("button", name="Login").click()
    time.sleep(5)

    #orders history page > order is present
    page.get_by_role("button", name="ORDERS").click()

    raw = page.locator("tr").filter(has_text=orderid)
    raw.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")




