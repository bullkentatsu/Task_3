from selenium import webdriver


class WebDriverFactory:
    @staticmethod
    def get_driver(browser_name: str):
        if browser_name == "firefox":
            return webdriver.Firefox()
        if browser_name == "chrome":
            return webdriver.Chrome()
        raise ValueError(f"Unknown browser: {browser_name}")