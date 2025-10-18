# PageObject/SortingPage.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class SortingPage:
    sort_dropdown_xpath = "//*[@id='header_container']/div[2]/div/span/select"
    product_prices_xpath = "//div[@class='inventory_item_price']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def sort_by_price_low_to_high(self):
        dropdown = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.sort_dropdown_xpath))
        )
        select = Select(dropdown)
        select.select_by_value("lohi")  # Sort: Price (low to high)

    def get_all_prices(self):
        price_elements = self.wait.until(
            EC.presence_of_all_elements_located((By.XPATH, self.product_prices_xpath))
        )
        prices = [float(price.text.replace("$", "")) for price in price_elements]
        return prices
