from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    context =browser.new_context()
    page = context.new_page()

    page.goto('https://demo.automationtesting.in/Register.html')
    page.wait_for_selector('//a[text()="switch]').hover()
    #page.wait_for_selector('//a[text()="switch]').dbclick()
    
    page.wait_for_timeout(3000)
