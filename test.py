from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com")

# Find search box
search = driver.find_element(By.NAME, "q")

# Type something
search.send_keys("youtube.com")

# Press Enter
search.send_keys(Keys.RETURN)

# Wait 30 seconds
time.sleep(30)

# Close browser
driver.quit()