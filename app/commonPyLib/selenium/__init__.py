import os
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

class Selenium:

    @staticmethod
    def getDriver(args: list[str] = []) -> WebDriver:
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode (no UI)
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        if len(args) > 0:
            for arg in args:
                chrome_options.add_argument(arg)
        ####
        driver_path = '/root/.wdm/drivers/chromedriver/linux64/114.0.5735.90/chromedriver'
        if not os.path.exists(driver_path):
            driver_path = ChromeDriverManager().install()
            print(f"ChromeDriver is located at: {driver_path}")
        return webdriver.Chrome(service=Service(driver_path), options=chrome_options)
