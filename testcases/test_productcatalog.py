import pytest
from selenium.common.exceptions import NoAlertPresentException
from PageObject.LoginPage import LoginPage
from PageObject.ProductCatalogPage import ProductCatalogPage
from utilities.ReadConfig import ReadConfig


class Test_ProductCatalog__006:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_product_catalog(self, setup):
        driver = setup
        driver.get(self.baseURL)

        # --- LOGIN ---
        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        # Handle any alert after login
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            pass

        # --- PRODUCT CATALOG TEST ---
        pc = ProductCatalogPage(driver)

        catalog_title = pc.get_catalog_title()
        assert catalog_title == "Products", "Catalog page not loaded correctly"

        pc.open_first_product()
        product_name = pc.get_product_name()
        product_price = pc.get_product_price()

        print(f" Product Name: {product_name}, Price: {product_price}")

        driver.quit()
