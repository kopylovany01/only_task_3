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

    def is_footer_present(self):
        return self.is_element_present(*BasePageLocators.FOOTER)

    def is_footer_email_correct(self):
        return self.is_element_text_equal(*BasePageLocators.FOOTER_EMAIL, "hello@only.digital")

    def is_footer_phone_correct(self):
        return self.is_element_text_equal(*BasePageLocators.FOOTER_PHONE_NUMBER, "+7 (495) 740 99 79")

    def is_footer_telegram_correct(self):
        return self.is_element_text_equal(*BasePageLocators.FOOTER_TELEGRAM, "@onlydigitalagency")


