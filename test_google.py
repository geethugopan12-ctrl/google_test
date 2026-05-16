import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.usefixtures("setup")
class TestGoogleSearch:

    driver = None

    # -----------------------------
    # Common Steps (Reusable)
    # -----------------------------
    def perform_search(self):
        driver = self.driver
        wait = WebDriverWait(driver, 20)

        driver.get("https://www.google.co.in")

        search_box = wait.until(
            EC.element_to_be_clickable((By.NAME, "q"))
        )
        search_box.send_keys("selenium" + Keys.RETURN)

        # Wait for results page
        wait.until(EC.presence_of_element_located((By.ID, "search")))


    # -----------------------------
    # Test Case 1
    # -----------------------------
    def test_google_search_results_loaded(self):
        driver = self.driver
        self.perform_search()

        assert "selenium" in driver.title.lower()


    # -----------------------------
    # Test Case 2
    # -----------------------------
    def test_open_first_result(self):
        driver = self.driver
        wait = WebDriverWait(driver, 20)

        self.perform_search()

        first_result = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div#search h3"))
        )
        first_result.click()

        wait.until(EC.url_contains("selenium.dev"))

        assert "selenium.dev" in driver.current_url


    # -----------------------------
    # Test Case 3
    # -----------------------------
    def test_verify_exact_url(self):
        driver = self.driver
        wait = WebDriverWait(driver, 20)

        self.perform_search()

        first_result = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div#search h3"))
        )
        first_result.click()

        wait.until(EC.url_contains("selenium.dev"))

        # Final validation
        assert "https://www.selenium.dev" in driver.current_url