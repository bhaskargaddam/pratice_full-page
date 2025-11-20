from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Navigate to the Facebook video page
    page.goto('https://www.facebook.com/61574124520948/videos/pratha-watch-full-episodes-only-on-dhamaka-app-/663332426515927/')

    # Wait for email input and fill it
    email_input = page.wait_for_selector("//input[@name='email']")
    email_input.fill("9652157796")

    # Wait for password input and fill it
    password_input = page.wait_for_selector("//input[@name='pass']")
    password_input.fill("Amma@9696")

    # Wait for a few seconds
    page.wait_for_timeout(3000)

    # Close everything
    page.close()
    browser.close()
