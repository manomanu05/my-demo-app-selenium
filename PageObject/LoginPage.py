from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # Locators
    textbox_username_id = "user-name"
    textbox_password_id = "password"
    button_login_id = "login-button"
    menu_button_xpath = "//*[@id='react-burger-menu-btn']"
    logout_button_xpath = "//*[@id='logout_sidebar_link']"
    error_message_xpath = "//h3[@data-test='error']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # --- Login Actions ---
    def setUsername(self, username):
        username_field = self.driver.find_element(By.ID, self.textbox_username_id)
        username_field.clear()
        username_field.send_keys(username)

    def setPassword(self, password):
        password_field = self.driver.find_element(By.ID, self.textbox_password_id)
        password_field.clear()
        password_field.send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.ID, self.button_login_id).click()

    # --- Logout Actions ---
    def clickMenu(self):
        menu_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.menu_button_xpath))
        )
        menu_btn.click()

    def clickLogout(self):
        logout_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.logout_button_xpath))
        )
        logout_btn.click()

    # --- Error Handling ---
    def get_error_text(self):
        try:
            error_element = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, self.error_message_xpath))
            )
            return error_element.text.strip()
        except:
            return ""  # No error present (successful login or slow load)

    # --- Clear Fields ---
    def clear_username(self):
        self.driver.find_element(By.ID, self.textbox_username_id).clear()

    def clear_password(self):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
