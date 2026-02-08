from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url: str):
        self.driver.get(url)

    def find(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def find_present(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def is_visible(self, locator, timeout=10) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_text(self, locator, timeout=10) -> str:
        return self.find(locator, timeout).text

    def wait_invisible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_url_contains(self, text: str, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    def wait_url_not_contains(self, text: str, timeout=10):
        WebDriverWait(self.driver, timeout).until_not(EC.url_contains(text))

    def click(self, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
        except (ElementClickInterceptedException, TimeoutException):
            self.close_any_modal_if_present()
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text: str, timeout=10):
        el = self.find(locator, timeout)
        el.clear()
        el.send_keys(text)

    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def _is_firefox(self) -> bool:
        return (self.driver.capabilities.get("browserName", "") or "").lower() == "firefox"

    def drag_and_drop_html5(self, source_element, target_element):
        script = """
        function simulateHTML5DragAndDrop(sourceNode, destinationNode) {
            var dataTransfer = new DataTransfer();

            var dragStartEvent = new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            sourceNode.dispatchEvent(dragStartEvent);

            var dragEnterEvent = new DragEvent('dragenter', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            destinationNode.dispatchEvent(dragEnterEvent);

            var dragOverEvent = new DragEvent('dragover', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            destinationNode.dispatchEvent(dragOverEvent);

            var dropEvent = new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            destinationNode.dispatchEvent(dropEvent);

            var dragEndEvent = new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            sourceNode.dispatchEvent(dragEndEvent);
        }
        simulateHTML5DragAndDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source_element, target_element)

    def my_drag_and_drop(self, locator_from, locator_to, timeout=15):
        source = self.find_present(locator_from, timeout)
        target = self.find_present(locator_to, timeout)

        self.scroll_to(source)
        self.scroll_to(target)

        if self._is_firefox():
            self.drag_and_drop_html5(source, target)
            return

        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def close_any_modal_if_present(self):
        close_buttons = self.driver.find_elements(
            "xpath",
            "//button[contains(@class,'Modal_modal__close')]"
        )
        if close_buttons:
            try:
                close_buttons[0].click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", close_buttons[0])

        overlays = self.driver.find_elements(
            "xpath",
            "//div[contains(@class,'Modal_modal_overlay')]"
        )
        if overlays:
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located(
                    ("xpath", "//div[contains(@class,'Modal_modal_overlay')]")
                )
            )