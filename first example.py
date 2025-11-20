from playwright.sync_api import sync_playwright
with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Set to True for headless mode
        page = browser.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        page.wait_for_selector('//input[@name="username"]')
        usernametextbox.type ('Admin') 
        passwordtextbox=page.wait_for_selector('//input[@placeholder="Password"]')
        passwordtextbox.type ('admin123') 
        login=page.wait_for_selector('//button[@type="submit"]')
        #login.click()
 
        page.wait_for_selector('//p[text()="Forgot your password?"]').click()
        page.wait_for_timeout(3000)
      
        