from selenium.webdriver.common.by import By


class BasePageLocators:
    FOOTER = (By.CSS_SELECTOR, "footer")
    FOOTER_EMAIL = (By.CSS_SELECTOR, "div[class='ContactsLinks_contactLinks__vex86 Footer_contacts__s7c9v'] > a:nth-child(1)")
    FOOTER_PHONE_NUMBER = (By.CSS_SELECTOR,
                           "div[class='ContactsLinks_contactLinks__vex86 Footer_contacts__s7c9v'] > a:nth-child(2)")
    FOOTER_TELEGRAM = (By.CSS_SELECTOR, "div[class='Telegram_telegramWrap__USZkq Footer_telegram__Y0DSn'] > a")