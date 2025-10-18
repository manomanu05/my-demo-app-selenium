# PageObject/ProductCatalogPage.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductCatalogPage:
    catalog_title_xpath = "//*[@id='header_container']/div[2]/span"
    first_product_xpath = "//*[@id='item_4_title_link']/div"
    product_name_xpath = "//*[@id='inventory_item_container']/div/div/div[2]/div[1]"
    product_price_xpath = "//*[@id='inventory_item_container']/div/div/div[2]/div[3]"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_catalog_title(self):
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.catalog_title_xpath)))
        return element.text

    def open_first_product(self):
        product = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.first_product_xpath)))
        product.click()

    def get_product_name(self):
        name = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.product_name_xpath)))
        return name.text

    def get_product_price(self):
        price = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.product_price_xpath)))
        return price.text
