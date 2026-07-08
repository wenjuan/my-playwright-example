from playwright.sync_api import expect
import re

class TestLoginUI:

    def test_login_layout(self, login_page):
        expect(login_page.page).to_have_title("ParaBank | Welcome | Online Banking")
        expect(login_page.page).to_have_url(re.compile(r"/parabank/index\.htm$"))
        expect(login_page.username_input).to_be_visible()
        expect(login_page.password_input).to_be_visible()
        expect(login_page.login_button).to_be_visible()
        expect(login_page.register_link).to_be_visible()
