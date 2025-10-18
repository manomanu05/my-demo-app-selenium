import pytest
from PageObject.LoginPage import LoginPage
from utilities.ReadConfig import ReadConfig
from selenium.common.exceptions import NoAlertPresentException

class Test_Logout_003:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_logout(self, setup):
        driver = setup
        driver.get(self.baseURL)

        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        # Handle alert if present after login
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            pass

        # Click on menu button
        lp.clickMenu()

        # Click on logout button
        lp.clickLogout()

        # Handle alert if any during logout
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            pass

        # If code reaches here, logout is successful
        driver.quit()

