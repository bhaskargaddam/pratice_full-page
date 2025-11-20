from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    my_cookies = page.context.cookies()
    page.context.clear_cookies()

    print(my_cookies)
    page.screenshot(path='test.png')
    page.wait_for_timeout(3000)