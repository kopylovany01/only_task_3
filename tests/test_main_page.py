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
        self.page.should_be_footer()

    def test_guest_should_see_footer_links(self, browser, setup):
        self.page.footer_should_has_links()

