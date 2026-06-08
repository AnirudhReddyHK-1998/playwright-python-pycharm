import time

from playwright.sync_api import Page, expect



def test_login_positive(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    assert "inventory" in page.url
    page.reload()
    assert "inventory" in page.url
    page.locator("#react-burger-menu-btn").click()
    page.get_by_role("link", name="Logout").click()
    time.sleep(1)
def test_login_negative(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standaard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Username and password do not match any user in this service")).to_be_visible()
    time.sleep(1)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secreet_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Username and password do not match any user in this service")).to_be_visible()
    time.sleep(1)
    page.get_by_placeholder("Username").fill("")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Username is required")).to_be_visible()
    time.sleep(2)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Password is required")).to_be_visible()
    time.sleep(2)
    page.get_by_placeholder("Username").fill("")
    page.get_by_placeholder("Password").fill("")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Username is required")).to_be_visible()
    time.sleep(2)

def test_addtocart(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    #firstprod = page.locator(".inventory_item")
    firstprod = page.locator(".inventory_item_description")
    for item in range(firstprod.count()):
        firstprod.nth(item).get_by_role("button", name="Add to cart").click()
    page.evaluate("window.scrollTo(0,0)")
    time.sleep(2)
    page.locator(".shopping_cart_link").click()
    itemcount = page.locator(".cart_item").count()
    print(itemcount)
    badgeloc = page.locator(".shopping_cart_badge")
    badgecount = int(badgeloc.text_content() or 0)
    assert itemcount == badgecount
    items = page.locator(".cart_item")
    for i in range(3):
        items.nth(i).get_by_role("button", name="Remove").click()
    itemscount = items.count()
    print(f"items after removal : {itemscount}")
    assert itemcount == badgecount

def test_product_details(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    product_des = page.locator(".inventory_item_name")
    product_price = page.locator(".inventory_item_price")
    for item in range(product_price.count()):
        print(product_des.nth(item).text_content(),":", product_price.nth(item).text_content())

    images = page.locator("div.inventory_item_img")
    for item in range(images.count()):
        expect(images.nth(item)).to_be_visible()

    for i in range(images.count()):
        images.nth(i).click()
        assert "inventory-item" in page.url
        page.get_by_role("button", name="Back to products").click()


def test_Low_to_high(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("combobox").select_option("Price (low to high)")
    price = page.locator(".inventory_item_price").all_text_contents()

    sort_price = []
    for item in price:
        sort_price.append(float(item.replace("$", "")))
    sorted_price = sorted(sort_price)
    print(sorted_price)
    assert sort_price == sorted_price

def test_high_to_low(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("combobox").select_option("Price (high to low)")
    price = page.locator(".inventory_item_price").all_text_contents()

    high_price = []
    for item in price:
        high_price.append(float(item.replace("$", "")))
    sort_rev_price = sorted(high_price, reverse=True)
    print(sort_rev_price)
    assert high_price == sort_rev_price

def test_checkout(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    firstprod = page.locator(".inventory_item_description")
    firstprod.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name="Checkout").click()
    page.get_by_placeholder("First Name").fill("Test")
    page.get_by_placeholder("Last Name").fill("Testtt")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    page.get_by_role("button", name="Continue").click()
    expect(page.locator("div.inventory_item_name")).to_contain_text("Sauce Labs Backpack")
    expect(page.locator("div.summary_total_label")).to_contain_text("32.39")
    page.get_by_role("button", name="Finish").click()
    expect(page.get_by_text("Thank you for your order!")).to_be_visible()
    page.get_by_role("button", name="Back Home").click()
    assert "inventory" in page.url
