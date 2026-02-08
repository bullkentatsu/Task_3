from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    PASSWORD_TOGGLE_ICON = (By.XPATH, "//div[contains(@class,'input__icon') and contains(@class,'input__icon-action')]")
    PASSWORD_FIELD_CONTAINER = (By.XPATH, "//div[contains(@class,'input_type_password') or contains(@class,'input_type_text')]")
