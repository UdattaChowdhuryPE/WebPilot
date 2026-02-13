from playwright.sync_api import sync_playwright


class BrowserController:
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None

    def start(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()
        print("Browser started.")

    def open_url(self, url: str):
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")
        print(f"Opened URL: {url}")

    def click(self, selector: str):
        self.page.click(selector)
        print(f"Clicked element: {selector}")

    def type_text(self, selector: str, text: str):
        self.page.fill(selector, text)
        print(f"Typed into {selector}: {text}")

    def extract_text(self, selector: str) -> str:
        text = self.page.inner_text(selector)
        print(f"Extracted text from {selector}")
        return text

    def close(self):
        self.browser.close()
        self.playwright.stop()
        print("Browser closed.")
