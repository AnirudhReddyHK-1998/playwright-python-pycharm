from playwright.sync_api import Page


def test_tablewebb(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    tablefix = page.locator("div.tableFixHead")
    headers = tablefix.locator("th").count()
    for index in range(headers):
        if tablefix.locator("th").nth(index).filter(has_text="City").count()>0:
            citycolumn = index
            print(f"city is in {citycolumn} column")
            break
    row = tablefix.locator("tr").filter(has_text="Ben")
    cells = row.locator("td").nth(citycolumn).text_content()
    print(f"Ben is from {cells}")

