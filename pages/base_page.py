from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)  # Handles implicit/explicit rendering gaps

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        # The asterisk lives right here, opening the locator tuple automatically!
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def scroll_to_element(self, locator):
        """Scroll to an element using UiScrollable for Android."""
        by_type, locator_value = locator
        # Use resource-id if available, otherwise use the full XPath
        if 'resource-id' in locator_value:
            resource_id = locator_value.split('resource-id="')[1].split('"')[0]
            scroll_selector = f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().resourceId("{resource_id}"))'
        else:
            scroll_selector = f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().xpath("{locator_value}"))'
        
        try:
            self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, scroll_selector)
        except:
            pass  # Element scrolling attempted, continue anyway