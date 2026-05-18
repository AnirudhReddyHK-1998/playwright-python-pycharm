import time

from playwright.sync_api import Page, expect

def test_alertpopup(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.evaluate("window.scrollBy(0, 5000)")  # scroll down 500px
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
    page.evaluate("window.scrollTo(0, 0)")
    page.on("dialog", lambda d: d.accept())
    page.get_by_role("button", name="Confirm").click()
    time.sleep(3)

    pageframe = page.frame_locator("#courses-iframe")
    pageframe.get_by_role("link", name="All Access plan").click()
    expect(pageframe.get_by_text("Happy Subscibers!")).to_be_visible()

    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    headers = page.locator("th")
    for index in range(headers.count()):
        if headers.nth(index).filter(has_text="Price").count() > 0:
            pricecolumn = index
            print("price column num is: ", pricecolumn)
            break
    ricerow=page.locator("tr").filter(has_text="Rice")
    expect(ricerow.locator("td").nth(pricecolumn)).to_have_text("37")



#price = cells.nth(pricecolumn).text_content()
#print("price of rice is",price)





