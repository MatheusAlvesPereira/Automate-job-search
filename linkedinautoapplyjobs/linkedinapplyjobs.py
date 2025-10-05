from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import os

load_dotenv()

user_name_linkedin = os.getenv("LINKEDINUSER_NAME")
password_name_linkedin = os.getenv("LINKEDINUSER_PASSWORD")

chrome_driver_path = "./chromedriver-win64"
driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/login")

username = driver.find_element(By.ID, "username")
password = driver.find_element(By.ID, "password")
username.send_keys(user_name_linkedin)
password.send_keys(password_name_linkedin)

login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
login_button.click()

time.sleep(3)

try:
    jobs_board = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Jobs')]"))
    )
    jobs_board.click()
    print("Navigated to the 'Jobs' section successfully.")
    time.sleep(5)
except Exception as e:
    print(f"Error navigating to the 'Jobs' section: {e}")
    driver.quit()
    exit()

# verify jobs board
try:
    search_box = driver.find_element(By.CLASS_NAME, 'jobs-search-box__text-input')
    search_box.send_keys('Desenvolvedor Node.js')  
    search_box.send_keys(Keys.RETURN)
    print("Search box found and entered successfully.")
    time.sleep(5)

    WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, 'job-card-container'))
    )
    print("Job card container found successfully.")
    time.sleep(5)
except Exception as e:
    print(f"Error finding or entering search box: {e}")

except KeyboardInterrupt:
    print("Script stopped by user.")