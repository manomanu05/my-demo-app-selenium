import pytest
import os
from datetime import datetime
from PageObject.LoginPage import LoginPage
from utilities.ReadConfig import ReadConfig


class Test_002_InvalidLogin:
    baseURL = ReadConfig.getApplicationURL()
    password = ReadConfig.getPassword()
    invalid_users = ["invalid_user1", "invalid_user2", "invalid_user3"]

    @pytest.mark.regression
    def test_login_invalid(self, setup):
        driver = setup
        driver.get(self.baseURL)

        # Create Screenshots folder if not exists
        os.makedirs("Screenshots", exist_ok=True)

        for username in self.invalid_users:
            lp = LoginPage(driver)
            lp.setUsername(username)
            lp.setPassword(self.password)
            lp.clickLogin()

            # Dynamic screenshot filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"Screenshots/invalid_login_{username}_{timestamp}.png"

            # Wait and check for error message
            error_text = lp.get_error_text()

            if error_text:
                driver.save_screenshot(screenshot_path)
                print(f"✅ Invalid login correctly blocked for: {username}")
                print(f"Error Message: {error_text}")
                assert "Epic sadface" in error_text or "locked" in error_text or "Username and password" in error_text
            else:
                driver.save_screenshot(screenshot_path)
                assert False, f" No error message displayed for invalid user: {username}"

            # Clear for next iteration
            lp.clear_username()
            lp.clear_password()

        driver.quit()
