from pages.signup_and_setup_flow_page import SignupAndSetupFlow
from locators.auth_continue_with_gogle_locator import AuthContinueWithGogleLocator
import time

def test_user_can_navigate_to_login_page(driver):
    setup = SignupAndSetupFlow(driver)
    print("\n--- [TEST] User can navigate to google login ---")

    setup.continue_with_google_flow()
    setup.gender_selection()
    setup.country_selection_and_religion()
    setup.name_and_bio()
    setup.interest_and_faith()
    setup.image_upload()
    setup.final_validation_and_verification()

    assert setup.find_element(AuthContinueWithGogleLocator.HOME_BUTTON)