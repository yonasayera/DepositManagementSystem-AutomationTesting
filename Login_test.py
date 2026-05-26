from playwright.async_api import Page,expect
from POM.login_page import LoginPage
def test_login(page:Page):
    login_page=LoginPage(page)
    login_page.gotoUrl("http://10.12.125.215/DepositMobilizationSystem/")
    login_page.visiblityTest()
    login_page.clickablityTest()

