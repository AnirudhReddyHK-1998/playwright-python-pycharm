import time

from playwright.sync_api import Page, expect

fakepayload = {"message":"No Product in Cart"}
def intercept_response(route, request):
    route.fulfill(json = fakepayload)
def test_networkintercetp(page:Page):
    page.route("https://rahulshettyacademy.com/api/ecom/user/get-cart-products/*", intercept_response)
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("anirudhrrr@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Anirudh@123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="Cart").click()
    time.sleep(3)
    expect(page.locator("h1").filter(has_text="No Products in Your Cart !")).to_be_visible()

