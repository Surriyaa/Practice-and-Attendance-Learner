import pytest
import datetime
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from com.bridgelabz.pageObjects.login_page import LogInPage
from com.bridgelabz.utilities.read_config import ReadConfig


@pytest.fixture(scope="function")
def chrome_browser():
    # Set custom download directory path
    download_dir = os.path.abspath("downloads")  # you can change this path

    # Configure Chrome options with download preferences
    chrome_options = webdriver.ChromeOptions()
    prefs = {
        "download.default_directory": download_dir,       # 📁 Set download path
        "download.prompt_for_download": False,            # 🚫 Disable confirmation popup
        "download.directory_upgrade": True,               # ✅ Allow directory overwrite
        "plugins.always_open_pdf_externally": True        # 📄 Open PDFs externally
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Start Chrome with options
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(10)

    # Navigate to app URL from config
    driver.get(ReadConfig.get_url())

    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def login(chrome_browser):
    driver = chrome_browser
    signin = LogInPage(driver)

    # Wait and click the "Sign in with Google" button
    signin.handle_wait(driver)

    # Switch to Google login popup window
    WebDriverWait(driver, 15).until(lambda d: len(d.window_handles) > 1)
    driver.switch_to.window(driver.window_handles[1])

    # Wait and perform Google login steps
    signin.enter_email(ReadConfig.get_email())
    signin.click_Next()

    signin.enter_password(ReadConfig.get_password())
    signin.click_Next()

    # Switch back to original application window
    WebDriverWait(driver, 15).until(lambda d: len(d.window_handles) > 0)
    driver.switch_to.window(driver.window_handles[0])

    # === CLOSE OVERLAY POPUP IMMEDIATELY AFTER LOGIN ===
    try:
        wait = WebDriverWait(driver, 15)
        overlay = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//div[contains(@class,'fixed') and contains(@class,'z-50')]")
        ))
        driver.execute_script("arguments[0].style.display='none';", overlay)
        print("Overlay popup closed after login.")
    except:
        print("No overlay popup found after login, proceeding.")

    return driver


def take_screenshot(driver, scenario_name):
    screenshot_dir = "ScreenShots/"
    os.makedirs(screenshot_dir, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    screenshot_name = f"{scenario_name}_{timestamp}.png"
    screenshot_path = os.path.join(screenshot_dir, screenshot_name)

    driver.save_screenshot(screenshot_path)
    print(f"Screenshot saved at {screenshot_path}")
