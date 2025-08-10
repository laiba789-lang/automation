from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.whatmobile.com.pk/Samsung_Galaxy-A26")

driver.maximize_window()
print(driver.title)