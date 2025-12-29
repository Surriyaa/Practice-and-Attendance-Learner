# pages/dashboard_page.py
from time import sleep

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
import os
import time


class DashboardPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Locators
        self.attendance_table = (By.XPATH, "//table[@aria-label='customized table']")
        self.table_rows = (By.XPATH, "//table[@aria-label='customized table']/tbody/tr")
        self.welcome_msg = (By.XPATH, "//p[contains(text(), 'Welcome')]")
        self.todays_practice = (By.XPATH, "//span[normalize-space()='Today's Practice']")
        self.scan_message = (By.XPATH, "//p[contains(text(), 'Please scan QR code')]")
        self.all_practice = (By.XPATH, "//span[contains(text(),'All Coding Practices')]")
        self.day_order_edited = (By.XPATH, "//span[normalize-space()='Day : Day Order Edited']")
        self.submit_practice = (By.XPATH, "(//button[@type='button'][normalize-space()='SUBMIT PRACTICE'])[1]")
        self.link_input = (By.XPATH, "/html[1]/body[1]/div[4]/div[3]/div[1]/div[1]/input[1]")
        self.submit_button = (By.XPATH, "(//button[@type='button'][normalize-space()='Submit'])[2]")
        self.profile_icon = (By.XPATH, "//button[@aria-haspopup='true' and @aria-controls='primary-search-account-menu']")
        self.show_qr = (By.XPATH, "//li[p[text()='Show QR']]")
        self.learner_qr = (By.XPATH, "//img[contains(@alt,'QR')]")
        self.download_btn = (By.XPATH, "//button[contains(text(),'Download')]")
        self.signout_btn = (By.XPATH, "//li[p[normalize-space()='Sign Out']]")
        self.all_topics = (By.XPATH, "//div[.//span[text()='All Topics'] and contains(@class,'nav-item')]")

    def is_welcome_message_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.welcome_msg))
            return self.driver.find_element(*self.welcome_msg).is_displayed()
        except:
            return False

    def print_attendance_table_data(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.attendance_table))
            rows = self.driver.find_elements(*self.table_rows)
            if not rows:
                return False

            for row in rows:
                cols = row.find_elements(By.TAG_NAME, "td")
                if len(cols) == 4:
                    print(" | ".join(col.text.strip() for col in cols))
            return True
        except:
            return False

    def click_todays_practice_and_verify_qr_page(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.todays_practice)).click()
            self.wait.until(EC.visibility_of_element_located(self.scan_message))
            return True
        except:
            return False

    def click_all_coding_practices(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.all_practice)).click()
            self.wait.until(EC.element_to_be_clickable(self.day_order_edited)).click()
            self.wait.until(EC.element_to_be_clickable(self.submit_practice)).click()
            time.sleep(1)

            link_input_element = self.wait.until(EC.element_to_be_clickable(self.link_input))
            link_input_element.clear()
            sleep(2)
            link_input_element.send_keys("https://docs.google.com/document/d/1EMsLMhVS8MFOTjnkZd75j8I2wZ_kq78yJwKKTrcXKrs/edit?usp=sharing")

            self.wait.until(EC.element_to_be_clickable(self.submit_button)).click()
            return True
        except Exception as e:
            print("Error in click_all_coding_practices:", str(e))
            return False

    def verify_qr_code_download(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.profile_icon)).click()
            time.sleep(2)
            self.wait.until(EC.element_to_be_clickable(self.show_qr)).click()
            self.wait.until(EC.visibility_of_element_located(self.learner_qr))
            download_button = self.wait.until(EC.element_to_be_clickable(self.download_btn))

            user_home = os.path.expanduser("~")
            file_path = os.path.join(user_home, "Downloads", "LakshmiM_lakshmi.muthyalppa@bridgelabz.com.png")
            if os.path.exists(file_path):
                os.remove(file_path)

            download_button.click()
            time.sleep(5)
            return os.path.exists(file_path)
        except:
            return False

    def validate_signout(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.profile_icon)).click()
            time.sleep(1)
            self.wait.until(EC.element_to_be_clickable(self.signout_btn)).click()
            return True
        except:
            return False

    def validate_single_reviewed_topic(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.all_topics)).click()
            topic_name_el = self.wait.until(EC.visibility_of_element_located(
                (By.XPATH, "//span[@class='MuiTypography-root MuiTypography-body1 css-uut5kg']")))
            score_el = self.driver.find_element(By.XPATH, "//span[contains(text(),'Track Score')]")
            review_date_el = self.driver.find_element(By.XPATH, "//span[contains(text(),'Review Date')]")

            print("Topic:", topic_name_el.text)
            print("Score:", score_el.text)
            print("Date:", review_date_el.text)

            score_el.click()
            detail_box = self.wait.until(EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(@class,'MuiBox-root') and @tabindex='-1']")))

            fields = [
                "Topic Name", "Track Score", "Technical Ability Score",
                "Learnability Score", "Communicability Score", "Review Comment"
            ]
            for field in fields:
                print(f"{field}: {detail_box.find_element(By.XPATH, f'.//p[text()=\"{field}\"]/following::p[1]').text}")
            review_date = detail_box.find_element(By.XPATH, ".//strong[text()='Review Date : ']/parent::span").text
            print("Review Date:", review_date)
            return True
        except Exception as e:
            print("Error:", str(e))
            return False

    def validate_pdf_access_for_linkedlist1(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.all_topics)).click()
            topic_button = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[.//span[text()='Linked List1']]")))
            topic_button.click()
            self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "iframe")))

            containers = self.driver.find_elements(
                By.XPATH, "//div[iframe and contains(@style, 'cursor: pointer')]")
            if not containers:
                return False

            for index, container in enumerate(containers, start=1):
                try:
                    self.wait.until(EC.element_to_be_clickable(container)).click()
                    print(f"Clicked PDF container {index}")
                except Exception as e:
                    print(f"Failed to click container {index}: {str(e)}")
            return True
        except Exception as e:
            print("PDF access validation error:", str(e))
            return False
