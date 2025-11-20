from playwright.sync_api import sync_playwright
with sync_playwright () as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page =context.new_page()
    page.goto('https://demo.automationtesting.in/Register.html')
    
    element = page.query_selector_all('a')
    
    print(len(element))
    
    for i in element:
        print(i.get_attribute('href'))
    page.wait_for_timeout(3000)
