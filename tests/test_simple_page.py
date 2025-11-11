from playwright.sync_api import sync_playwright

def test_page_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")  # Very simple site
        title = page.title()
        print("Page Title:", title)
        assert "Example" in title  # ✅ Should pass
        browser.close()
