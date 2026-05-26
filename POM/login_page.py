from playwright.sync_api import Page,expect

class LoginPage:
    def __init__(self,page:Page):
        self.page=page
        self.username=page.locator('[placeholder="Username"]')
        self.password=page.locator('[placeholder="Passwrord"]')
        self.login_button=page.get_by_text('Sign In')
        self.text_visible=page.get_by_text('Backoffice Applications Administration Team')
    def gotoUrl(self,urls):
        self.page.goto(urls)
    def visiblityTest(self):
       assert self.text_visible.is_visible()
    def clickablityTest(self):
        assert self.text_visible.is_editable()
         
        