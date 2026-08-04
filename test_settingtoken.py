from playwright.sync_api import Playwright, expect

from test_classwebapi import webapi


def test_addsessionkey(playwright: Playwright):
    api = webapi()
    gettoken= api.gettoken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.add_init_script(f"""localStorage.setItem('token','{gettoken}')""")
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()
