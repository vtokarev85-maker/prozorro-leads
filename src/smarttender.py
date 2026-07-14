from playwright.sync_api import sync_playwright


class SmartTender:

    def __init__(self, headless=False):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None

    def open(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            slow_mo=500
        )

        self.page = self.browser.new_page()

        self.page.goto(
            "https://smarttender.biz/publichni-zakupivli-prozorro/",
            wait_until="domcontentloaded"
        )

        print("SmartTender відкрито")

    def close(self):
        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()
            def search(self, text: str):

    search = self.page.get_by_role(
        "textbox",
        name="Для пошуку тендера введіть номер закупівлі"
    )

    search.click()

    search.press_sequentially(text, delay=80)

    search.press("Enter")

    self.page.wait_for_timeout(3000)

    print(f"Пошук: {text}")