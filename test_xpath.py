import pytest
from playwright.sync_api import sync_playwright
def test_xpath(browser):
    page = browser.new_page()
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    
    page = browser.new_page()
    
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    username_element = page.wait_for_selector("//input[@name='username']")
    username_element.fill('Admin')

    password_element = page.locator("//input[@placeholder='Password']")
    password_element.type('admin123') 

    login_element = page.wait_for_selector("//button[@type='submit']")
    login_element.click()

    #page.wait_for_selector('//p[text()="Forgot your password? "]').click()
    page.wait_for_timeout(3000)
     
