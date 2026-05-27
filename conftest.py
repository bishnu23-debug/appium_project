import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture(scope="function")
def driver():
    print("\n--- [FIXTURE SETUP] Starting Appium Driver Session ---")
    
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "06077370CO102592"
    
    apk_path = os.path.join(os.path.dirname(__file__), "Masha_test.apk")
    options.app = apk_path
    
    options.app_package = "au.com.mashaapp"
    options.app_activity = "au.com.mashaapp.MainActivity"
    
    options.no_reset = False
    options.full_reset = False

    # Start the session
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    print("--- [FIXTURE SETUP] Driver Connected Successfully! ---")
    
    yield driver
    
    # Tear down after test completes
    print("\n--- [FIXTURE TEARDOWN] Closing Appium Driver Session ---")
    driver.quit()