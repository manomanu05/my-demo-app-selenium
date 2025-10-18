import pytest
from selenium.common.exceptions import NoAlertPresentException
from PageObject.LoginPage import LoginPage
from PageObject.SortingPage import SortingPage
from utilities.ReadConfig import ReadConfig


class Test_Sorting__007:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_sort_by_price_low_to_high(self, setup):
        driver = setup
        driver.get(self.baseURL)

        # --- LOGIN ---
        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        # Handle alert after login (if any)
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            pass

        # --- SORT PRODUCTS BY PRICE (Low to High) ---
        sp = SortingPage(driver)
        sp.sort_by_price_low_to_high()

        # --- VERIFY SORTING ---
        prices = sp.get_all_prices()
        assert prices == sorted(prices), "Products are NOT sorted by price low to high"

        print(" Products sorted by price (Low to High):", prices)

        driver.quit()
