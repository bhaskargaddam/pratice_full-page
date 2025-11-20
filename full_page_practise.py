from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")

    page.locator('//input[@placeholder="First Name"]').fill('bhaskar')
    page.locator('//input[@placeholder="Last Name"]').fill('naidu')
    page.locator('//input[@type="email"]').fill("bhaskar.gaddam18@gmail.com")
    page.locator('//input[@type="tel"]').fill('9876543210')
    
    page.locator('//input[@id="firstpassword"]').fill('Amma@9696')
    page.locator('//input[@id="secondpassword"]').fill('Amma@9696')

    radio_button = page.locator('//input[@value="Male"]').click()
    radio_button = page.locator('//input[@value="Cricket"]').click()

    select_dropdown = page.locator('//select[@id="country"]')
    select_dropdown.select_option(label='Hong Kong')

    select_dropdown = page.locator('//select[@placeholder="Year"]')
    select_dropdown.select_option(label='2000')

    select_dropdown = page.locator('//select[@placeholder="Month"]')
    select_dropdown.select_option(label='July')

    select_dropdown = page.locator('//select[@placeholder="Day"]')
    select_dropdown.select_option(label='18')
    

    select_dropdown = page.locator("//select[@id='Skills']")
    select_dropdown.select_option(label='AutoCAD')
    button_submit = page.locator('//button[@value="sign up"]').click()
    print('all detials are correct')

    page.wait_for_timeout(7000)