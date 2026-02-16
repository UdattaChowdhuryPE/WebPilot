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

def get_page_affordances(self, limit: int = 15) -> str:
    """
    Returns a structured summary of visible interactive elements.
    """

    elements = []
    page = self.page

    # ---- LINKS ----
    links = page.locator("a")
    link_count = links.count()

    for i in range(min(link_count, limit)):
        link = links.nth(i)
        if link.is_visible():
            text = link.text_content()
            href = link.get_attribute("href")

            if text:
                text = text.strip()
                if text and href and href != "#":
                    elements.append(
                        f"[LINK] Text: '{text}' | Selector: a:nth-of-type({i+1})"
                    )

    # ---- BUTTONS ----
    buttons = page.locator("button")
    button_count = buttons.count()

    for i in range(min(button_count, limit)):
        button = buttons.nth(i)
        if button.is_visible():
            text = button.text_content()
            if text:
                text = text.strip()
                if text:
                    elements.append(
                        f"[BUTTON] Text: '{text}' | Selector: button:nth-of-type({i+1})"
                    )

    # ---- INPUTS ----
    inputs = page.locator("input")
    input_count = inputs.count()

    for i in range(min(input_count, limit)):
        input_el = inputs.nth(i)
        if input_el.is_visible():
            input_type = input_el.get_attribute("type")
            placeholder = input_el.get_attribute("placeholder")

            elements.append(
                f"[INPUT type={input_type}] Placeholder: '{placeholder}' | Selector: input:nth-of-type({i+1})"
            )

    summary = "\n".join(elements)

    return (
        f"\nCurrent URL: {page.url}\n\n"
        f"Visible Interactive Elements:\n{summary}\n"
    )
