import json
import time

import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import new_context
with open('PyCharm 2026.1/user_credentials.json') as file:
    credentials = json.load(file)
    user_credentials_list = credentials['user_credentials']

@pytest.mark.parametrize("supers", user_credentials_list)

def test_addtocart(page:Page, supers):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill(supers["username"])
    page.get_by_label("password").fill(supers["password"])
    page.get_by_role("radio",name="admin").check()
    page.get_by_role("combobox").select_option("Student")
    page.get_by_role("checkbox", name="I Agree to the").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    iphone=page.locator("app-card").filter(has_text="iphone X")
    iphone.get_by_role("button").click()
    nokia=page.locator("app-card").filter(has_text="Nokia Edge")
    nokia.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    time.sleep(5)
