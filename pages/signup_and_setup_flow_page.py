from appium.webdriver.common.appiumby import AppiumBy
from conftest import driver
from locators.auth_continue_with_gogle_locator import AuthContinueWithGogleLocator
from pages.base_page import BasePage
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class SignupAndSetupFlow(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 60) 

    def continue_with_google_flow(self):
        self.wait.until(EC.visibility_of_element_located(AuthContinueWithGogleLocator.CONTINUE_WITH_GOOGLE_BUTTON))
        self.click_element(AuthContinueWithGogleLocator.CONTINUE_WITH_GOOGLE_BUTTON)
        self.wait.until(EC.visibility_of_element_located(AuthContinueWithGogleLocator.ACCOUNT_BUTTON))
        self.click_element(AuthContinueWithGogleLocator.ACCOUNT_BUTTON)

    def gender_selection(self):
        self.wait.until(EC.visibility_of_element_located(AuthContinueWithGogleLocator.CHOOSE_GENDER_MALE))
        self.click_element(AuthContinueWithGogleLocator.CHOOSE_GENDER_MALE)
        self.click_element(AuthContinueWithGogleLocator.NEXT_BUTTON)

    def country_selection_and_religion(self):
        self.click_element(AuthContinueWithGogleLocator.COUNTRY_SELECTION)
        self.click_element(AuthContinueWithGogleLocator.NEXT_FOR_RELIGIOUS)

    def name_and_bio(self):
        # self.type_text(AuthContinueWithGogleLocator.FIRST_NAME_FIELD, "Test")
        self.type_text(AuthContinueWithGogleLocator.BIO_FIELD, "Test")
        self.click_element(AuthContinueWithGogleLocator.NEXT_BUTTON_FOR_NAME_AND_BIO)

    def interest_and_faith(self):
        self.click_element(AuthContinueWithGogleLocator.INTEREST_FAITH_1)
        self.click_element(AuthContinueWithGogleLocator.INTEREST_FAITH_2)
        self.click_element(AuthContinueWithGogleLocator.INTEREST_FAITH_3)
        self.click_element(AuthContinueWithGogleLocator.SOCIAL_ACTIVITIES_1)
        self.click_element(AuthContinueWithGogleLocator.SOCIAL_ACTIVITIES_2)
        self.click_element(AuthContinueWithGogleLocator.SOCIAL_ACTIVITIES_3)
        self.click_element(AuthContinueWithGogleLocator.SAVE_BUTTON_FOR_INTERESTS)

    def image_upload(self):
        self.click_element(AuthContinueWithGogleLocator.I_UNDERSTAND_BUTTON)
        self.click_element(AuthContinueWithGogleLocator.FIRST_IMAGE)
        if self.wait.until(EC.visibility_of_element_located(AuthContinueWithGogleLocator.Allow_PROMPT)):
            self.click_element(AuthContinueWithGogleLocator.Allow_PROMPT)
        else:
            self.click_element(AuthContinueWithGogleLocator.FIRST_IMAGE)
        #self.click_element(AuthContinueWithGogleLocator.GO_TO_ALBUM)
        #self.click_element(AuthContinueWithGogleLocator.CHOOSE_FROM_SS)
            self.click_element(AuthContinueWithGogleLocator.CHOOSE_IMAGE)
            self.click_element(AuthContinueWithGogleLocator.CONTINUE_BUTTON)

    def final_validation_and_verification(self):
        self.click_element(AuthContinueWithGogleLocator.CONTINUE_BUTTON_FOR_PIC_VALIDATION)
        self.click_element(AuthContinueWithGogleLocator.BACK_BUTTON_FOR_SUBSCRIPTION)
