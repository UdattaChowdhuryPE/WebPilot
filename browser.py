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
        """
        Extracts visible text from all elements matching the selector.
        """
        try:
            # Check if there are multiple matches
            count = self.page.locator(selector).count()
            if count > 0:
                texts = self.page.locator(selector).all_inner_texts()
                print(f"Extracted {len(texts)} elements from {selector}")
                return "\n".join(texts)
            else:
                return "No element found."
        except Exception as e:
            print(f"Error extracting text: {e}")
            return "Error extracting text."

    def close(self):
        self.browser.close()
        self.playwright.stop()
        print("Browser closed.")

    def get_page_affordances(self, limit: int = 50) -> str:
        """
        Returns a structured summary of visible interactive elements.
        """

        elements = []
        page = self.page
        
        # It's better to act on the viewport or a reasonable chunk, but for now just increasing limit.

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
                            f"[LINK] Text: '{text}' | Selector: a >> nth={i}"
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
                            f"[BUTTON] Text: '{text}' | Selector: button >> nth={i}"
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
                    f"[INPUT type={input_type}] Placeholder: '{placeholder}' | Selector: input >> nth={i}"
                )

        summary = "\n".join(elements)

        return (
            f"\nCurrent URL: {page.url}\n\n"
            f"Visible Interactive Elements:\n{summary}\n"
        )
