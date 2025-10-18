import pytest
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException
from PageObject.LoginPage import LoginPage
from utilities.ReadConfig import ReadConfig

class Test_Cart__004:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_add_to_cart_and_verify(self, setup):
        driver = setup
        driver.get(self.baseURL)

        # --- LOGIN ---
        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        # Handle alert after login (e.g., password change prompt)
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            pass

        # --- ADD PRODUCT TO CART ---
        product_name = driver.find_element(By.XPATH, "//*[@id='item_4_title_link']/div").text
        driver.find_element(By.XPATH, "//*[@id='add-to-cart-sauce-labs-backpack']").click()

        # --- OPEN CART ---
        driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']/a").click()

        # --- VERIFY PRODUCT IN CART ---
        cart_product_name = driver.find_element(By.XPATH, "//*[@id='cart_contents_container']//div[@class='inventory_item_name']").text

        assert product_name == cart_product_name, f"Product in cart '{cart_product_name}' does not match added product '{product_name}'"

        print(f"Added product: {product_name}, Cart product: {cart_product_name}")

        driver.quit()
