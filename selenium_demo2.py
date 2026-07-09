from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Firefox()
driver.get("https://www.nba.com/playoffs/2026/nba-finals")

# Give it some time to load or wait for user input if needed
# For an automated script, we should ideally use WebDriverWait
time.sleep(10) 

page_source = driver.page_source

# Save to file with UTF-8 encoding to avoid UnicodeEncodeError
with open("nba_finals.html", "w", encoding="utf-8") as f:
    f.write(page_source)

print("Page source saved to nba_finals.html")
driver.close()
