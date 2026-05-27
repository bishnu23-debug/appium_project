from appium.webdriver.common.appiumby import AppiumBy

class AuthContinueWithGogleLocator:
    CONTINUE_WITH_GOOGLE_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@text="Continue with Google"]')
    ACCOUNT_BUTTON = (AppiumBy.XPATH, '//android.support.v7.widget.RecyclerView[@resource-id="com.google.android.gms:id/list"]/android.widget.LinearLayout[4]/android.widget.LinearLayout')

    # ---setup flow---

    # 1. Gender
    CHOOSE_GENDER_MALE = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Male"]')
    CHOOSE_GENDER_FEMALE = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Female"]')
    NEXT_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@text="Next"]')

    # 2. Country
    COUNTRY_SELECTION = (AppiumBy.XPATH, '//android.widget.TextView[@text="🇳🇵 Nepal"]')

    # 3. Religion
    NEXT_FOR_RELIGIOUS = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Next"]')

    # 4. Name & Bio
    FIRST_NAME_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@text=""]')
    BIO_FIELD = (AppiumBy.XPATH, '//android.widget.EditText[@text="Introduce Yourself."]')
    NEXT_BUTTON_FOR_NAME_AND_BIO = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Next"]')

    # 5. Interest (Faith and social activities)
    INTEREST_FAITH_1 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Quran Study 📖"]')
    INTEREST_FAITH_2 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Ramadan Activities 🌙"]')
    INTEREST_FAITH_3 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Attending Islamic Lectures 🕌"]')
    SOCIAL_ACTIVITIES_1 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Family Time 👨‍👩‍👧‍👦"]')
    SOCIAL_ACTIVITIES_2 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Hosting Guests 🏠"]')
    SOCIAL_ACTIVITIES_3 = (AppiumBy.XPATH, '//android.widget.TextView[@text="Hosting Iftars 🍽️"]')
    SAVE_BUTTON_FOR_INTERESTS = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Save"]')

    # 6. Upload profile
    I_UNDERSTAND_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@text="I Understand"]')
    FIRST_IMAGE = (AppiumBy.XPATH, '//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[1]')
    Allow_PROMPT = (AppiumBy.XPATH, '//android.widget.Button[@resource-id="com.android.permissioncontroller:id/permission_allow_button"]')
    GO_TO_ALBUM = (AppiumBy.XPATH, '//android.widget.TextView[@text="Albums"]')
    CHOOSE_FROM_SS = (AppiumBy.XPATH, '(//android.widget.ImageView[@resource-id="com.google.android.gms.optional_photopicker:id/icon_thumbnail"])[2]')
    CHOOSE_IMAGE = (AppiumBy.XPATH, '//android.widget.ImageView[@resource-id="com.google.android.gms.optional_photopicker:id/icon_thumbnail"]')
    CONTINUE_BUTTON = (AppiumBy.XPATH, '//android.widget.TextView[@text="Continue"]')

    # AI photo validation
    CONTINUE_BUTTON_FOR_PIC_VALIDATION = (AppiumBy.XPATH, '//android.widget.TextView[@text="Continue"]')

    BACK_BUTTON_FOR_SUBSCRIPTION = (AppiumBy.XPATH, '//android.widget.TextView[@text=""]')

    HOME_BUTTON = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Home"]')














