from selenium.common import NoSuchElementException

from pages.locators import BasePageLocators


class BasePage:
    def __init__(self, browser, url, timeout=5):
        self.browser = browser
        self.url = url
        self.browser.implicitly_wait(timeout)

    def open(self):
        self.browser.get(self.url)

    def is_element_present(self, how, what):
        try:
            self.browser.find_element(how, what)
        except NoSuchElementException:
            return False
        return True

    def is_element_text_equal(self, how, what, text):
        try:
            self.browser.find_element(how, what)

            if text == self.browser.find_element(how, what).get_attribute('text'):
                return True

        except NoSuchElementException:
            return False

    def should_be_footer(self):
        assert self.is_element_present(*BasePageLocators.FOOTER)

    def footer_should_has_links(self):
        assert self.is_element_text_equal(*BasePageLocators.FOOTER_EMAIL, "hello@only.digital"), f"Unexpected email text in footer. Expected: hello@only.digital"
        assert self.is_element_text_equal(*BasePageLocators.FOOTER_PHONE_NUMBER, "+7 (495) 740 99 79"), f"Unexpected phone text in footer. Expected: +7 (495) 740 99 79"
        assert self.is_element_text_equal(*BasePageLocators.FOOTER_TELEGRAM, "@onlydigitalagency"), f"Unexpected email text in footer. Expected: @onlydigitalagency"


