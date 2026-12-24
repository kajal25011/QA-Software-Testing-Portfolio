
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    
    driver.get("https://www.saucedemo.com/")
    assert "Swag Labs" in driver.title
    print("Test 1 Passed: Website launched")

    
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))
    print("Test 2 Passed: Login successful")

    
    product = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//div[text()='Sauce Labs Backpack']")
    ))
    assert product.is_displayed()
    print("Test 3 Passed: Product displayed")

    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    print("Test 4 Passed: Product added to cart")

    
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    cart_product = wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_item_name")
    ))
    assert cart_product.text == "Sauce Labs Backpack"
    print("Test 5 Passed: Cart product verified")

   
    driver.find_element(By.ID, "react-burger-menu-btn").click()

    wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
    wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
    print("Test 6 Passed: Logout successful")

finally:
    driver.quit()
