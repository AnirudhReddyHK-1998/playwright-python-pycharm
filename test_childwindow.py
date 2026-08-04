from shlex import split

from playwright.sync_api import Page


def test_childwindow(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newpage:
        page.get_by_text("free access to Interview").click()
        childpage = newpage.value
        text= childpage.get_by_text("Please email us at").text_content()
        var = text.split("at ")[1].split(" ")[0]
        assert var == "mentor@rahulshettyacademy.com"
        print(var)



