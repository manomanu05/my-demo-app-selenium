import pytest
from PageObject.LoginPage import LoginPage
from utilities.ReadConfig import ReadConfig
import os

class Test_001_Login:
    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_login_valid(self, setup):
        driver = setup
        driver.get(self.baseURL)

        lp = LoginPage(driver)
        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        # create Screenshots folder if not exists
        os.makedirs("Screenshots", exist_ok=True)

        try:
            # check if inventory page loaded (successful login)
            if "inventory" in driver.current_url:
                screenshot_path = "Screenshots/test_login_success.png"
                driver.save_screenshot(screenshot_path)
                assert True
            else:
                screenshot_path = "Screenshots/test_login_failed.png"
                driver.save_screenshot(screenshot_path)
                assert False, "Login failed - screenshot taken"
        finally:
            driver.quit()
