from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://secure-retreat-92358.herokuapp.com/")

# articles = driver.find_element(By.XPATH, value='//*[@id="articlecount"]/ul/li[2]/a[1]')
# # articles.click()
#
# link_text = driver.find_element(By.LINK_TEXT, value='Commons')
# # link_text.click()
# search_bar = driver.find_element(By.NAME, value='search')
# # search_bar.send_keys("Python")
# search_bar.send_keys("Python", Keys.ENTER)

first_name = driver.find_element(By.XPATH, value='/html/body/form/input[1]')
first_name.send_keys("XYZ")

last_name = driver.find_element(By.XPATH, value='/html/body/form/input[2]')
last_name.send_keys("Zyx")

email = driver.find_element(By.XPATH, value='/html/body/form/input[3]')
email.send_keys("basdh@gmail.com", Keys.ENTER)




# driver.quit()