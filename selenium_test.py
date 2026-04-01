from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import os

# Launch browser (no driver setup needed)
driver = webdriver.Chrome()

# Open local HTML file
file_path = "file://" + os.path.abspath("index.html")
driver.get(file_path)

driver.maximize_window()

# Fill Name
driver.find_element(By.ID, "name").send_keys("Madhura")

# Fill Email
driver.find_element(By.ID, "email").send_keys("madhura@gmail.com")

# Fill Password
driver.find_element(By.ID, "password").send_keys("123456")

# Fill Confirm Password
driver.find_element(By.ID, "confirm").send_keys("123456")

# Select Gender (Female → index 1)
gender = driver.find_elements(By.CLASS_NAME, "gender")
gender[1].click()

# Select Course (B.Tech → index 3)
course = Select(driver.find_element(By.CLASS_NAME, "course"))
course.select_by_index(3)

# Click Submit
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# Wait and handle alert
time.sleep(2)
alert = driver.switch_to.alert
print(alert.text)   # Optional: prints alert message
alert.accept()

# Close browser
driver.quit()