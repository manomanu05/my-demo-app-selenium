from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class CheckoutPage:
    # Locators
    add_to_cart_btn_xpath = "//*[@id='add-to-cart-sauce-labs-backpack']"
    cart_icon_xpath = "//*[@id='shopping_cart_container']/a"
    checkout_btn_xpath = "//*[@id='checkout']"
    first_name_xpath = "//*[@id='first-name']"
    last_name_xpath = "//*[@id='last-name']"
    postal_code_xpath = "//*[@id='postal-code']"
    continue_btn_xpath = "//*[@id='continue']"
    finish_btn_xpath = "//*[@id='finish']"
    completion_text_xpath = "//*[@id='checkout_complete_container']/h2"
    popup_close_btn_xpath = "//button[contains(@class,'error-button')]"  # in-app pop-up

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_product_to_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_to_cart_btn_xpath))).click()

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.cart_icon_xpath))).click()

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.checkout_btn_xpath))).click()

    def fill_checkout_information(self, first_name, last_name, postal_code):
        try:
            popup = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, self.popup_close_btn_xpath))
            )
            popup.click()
        except TimeoutException:
            pass

        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.first_name_xpath))).send_keys(first_name)
        self.driver.find_element(By.XPATH, self.last_name_xpath).send_keys(last_name)
        self.driver.find_element(By.XPATH, self.postal_code_xpath).send_keys(postal_code)

    def click_continue(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.continue_btn_xpath))).click()

    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.finish_btn_xpath))).click()

    def get_completion_text(self):
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, self.completion_text_xpath))).text
