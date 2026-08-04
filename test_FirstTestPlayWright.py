import time

from playwright.sync_api import Page, Playwright, expect



def test_firsttest(playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://www.google.com")
    page.goto("https://chatgpt.com")

def test_browserfirefox(playwright:Playwright):
    browserfire=playwright.firefox.launch(headless=False)
    page=browserfire.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahulshettyacademy")
    page.get_by_label("password").fill("Learning@830$3mK2")
    page.locator("input[value='admin']").check()
    page.get_by_role("combobox").select_option("Student")
    page.locator('#terms').check()
    page.get_by_role("link", name="terms and conditions").click()
    page.locator("input[type='submit']").click()
    time.sleep(5)




def test_websitetest(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahulshettyacademy")
    page.get_by_label("password").fill("Learning@830$3mK2")
    page.locator("input[value='admin']").check()
    page.get_by_role("combobox").select_option("Student")
    page.locator('#terms').check()
    page.get_by_role("link", name="terms and conditions").click()
    page.locator("input[type='submit']").click()
    time.sleep(5)

def test_negcases(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahalshettyacademy")
    page.get_by_label("password").fill("Learning@830$3mK2")
    page.locator("input[value='admin']").check()
    page.get_by_role("combobox").select_option("Student")
    page.locator('#terms').check()
    page.get_by_role("link", name="terms and conditions").click()
    page.locator("input[type='submit']").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)