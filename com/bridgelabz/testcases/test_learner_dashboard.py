import pytest

from com.bridgelabz.pageObjects.dashboard_page import DashboardPage


@pytest.mark.usefixtures("login")
class TestDashboard:

    def test_verify_welcome_message(self, login):
        driver=login
        dashboard = DashboardPage(driver)
        assert dashboard.is_welcome_message_visible(), "Welcome message not visible on Dashboard"

    def test_verify_attendance_table_data(self, login):
        driver=login
        dashboard = DashboardPage(driver)
        assert dashboard.print_attendance_table_data(), "Attendance data is not printed or table not found"

    def test_verify_todays_practice_and_qr_message(self, login):
        driver=login
        dashboard = DashboardPage(driver)
        assert dashboard.click_todays_practice_and_verify_qr_page(), "Today's Practice QR message not visible"

    def test_submit_practice_link(self, login):
        driver = login
        dashboard = DashboardPage(driver)
        assert dashboard.click_all_coding_practices(), "Unable to submit practice link"

    def test_verify_qr_code_download(self, login):
        driver = login
        dashboard = DashboardPage(driver)
        assert dashboard.verify_qr_code_download(), "QR code download failed"

    def test_signout_functionality(self, login):
        driver = login
        dashboard = DashboardPage(driver)
        assert dashboard.validate_signout(), "Signout failed"

    def test_reviewed_topic_validation(self, login):
        driver = login
        dashboard = DashboardPage(driver)
        assert dashboard.validate_single_reviewed_topic(), "Single topic review validation failed"