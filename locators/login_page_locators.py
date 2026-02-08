from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")

    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password' and normalize-space()='Восстановить пароль']")
