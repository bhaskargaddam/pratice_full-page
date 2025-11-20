
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the page
        page.goto("https://www.checklyhq.com/product/start-monitoring-with-playwright/")

        # Click the button
        page.locator('//a[@class="button"]').click()

        # Fill email
        page.locator('//input[@name="email"]').fill('bhaskar.gaddam18@gmail.com')

        # Click submit
        page.get_by_role("button", name="Start for free").click()
        # Fill password
        page.locator('//input[@name="password"]').fill("Aaddam@123")

        # Click login
        page.locator('//button[@name="action"]').click()

        # Optional: Click another link
        page.locator('//a[@class="cb35f294d c7c2d7b15"]').click()

        # Wait to observe result
        page.wait_for_timeout(5000)

        browser.close()