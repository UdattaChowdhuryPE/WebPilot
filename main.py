from browser import BrowserController


def main():
    browser = BrowserController(headless=False)
    browser.start()

    browser.open_url("https://news.ycombinator.com")
    text = browser.extract_text("body")

    print("\n===== PAGE CONTENT SNIPPET =====\n")
    print(text[:1000])  # print first 1000 characters

    browser.close()


if __name__ == "__main__":
    main()
