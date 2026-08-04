import playwright.sync_api
from pytest_bdd import given, when, then, parsers, scenarios
from pytest_bdd.parsers import parse


scenarios('firstgharkins.feature')
@given('the user launches the application')
def landing_page(page:playwright.sync_api.Page):
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")

@when(parsers.parse('the user logs in with {username} and {password}'))
def login(page:playwright.sync_api.Page, username, password):
    page.get_by_placeholder("email@example.com").fill(f"{username}")
    page.get_by_placeholder("enter your passsword").fill(f"{password}")
    page.get_by_role("button", name="Login").click()

@when('the user navigates to the Orders page')
def navigate(page:playwright.sync_api.Page):
    page.get_by_role("button", name="ORDERS").click()

@when('the user selects an order ID')
def select_order_id(page:playwright.sync_api.Page):
    page.get_by_role("button", name="View").nth(0).click()

@then('the order message should be displayed successfully')
def order_message(page:playwright.sync_api.Page):
    playwright.sync_api.expect(page.get_by_text("Thank You")).to_be_visible()







