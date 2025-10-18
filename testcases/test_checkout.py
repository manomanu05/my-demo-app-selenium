import pytest
from selenium.common.exceptions import NoAlertPresentException
from PageObject.LoginPage import LoginPage
from PageObject.CheckoutPage import CheckoutPage
from utilities.ReadConfig import ReadConfig

class Test_Checkout_005:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_complete_checkout_flow(self, setup):
        driver = setup
        driver.get(self.baseURL)

        # --- LOGIN ---
        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()
        print("✅ Login successful")

        # --- HANDLE BROWSER ALERT (IF ANY) ---
        try:
            alert = driver.switch_to.alert
            alert.accept()
            print("🔔 Browser alert accepted")
        except NoAlertPresentException:
            pass

        # --- PRODUCT / CART / CHECKOUT FLOW ---
        checkout = CheckoutPage(driver)
        checkout.add_product_to_cart()
        checkout.open_cart()
        checkout.click_checkout()
        checkout.fill_checkout_information("John", "Doe", "560001")
        checkout.click_continue()
        checkout.click_finish()

        # --- VALIDATION ---
        completion_text = checkout.get_completion_text()
        assert completion_text == "Thank you for your order!", "❌ Order not completed successfully"
        print("✅ Order completed successfully")

        driver.quit()
