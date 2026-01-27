import pytest

from pages.main_page import MainPage


class TestFooterFromMainPage:
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        self.link = "https://only.digital/"
        self.page = MainPage(browser, self.link)
        self.page.open()
        yield

    def test_guest_should_see_footer(self, browser, setup):
        assert self.page.is_footer_present(), "Footer element is not present"

    def test_guest_should_see_email_link_in_footer(self, browser, setup):
        assert self.page.is_footer_email_correct(), "Footer element doesn't have email link"

    def test_guest_should_see_phone_link_in_footer(self, browser, setup):
        assert self.page.is_footer_phone_correct(), "Footer element doesn't have phone link"

    def test_guest_should_see_telegram_link_in_footer(self, browser, setup):
        assert self.page.is_footer_telegram_correct(), "Footer element doesn't have telegram link"


