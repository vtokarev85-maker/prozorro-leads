from pathlib import Path
from playwright.sync_api import Page

from config import SMARTTENDER_URL


class Exporter:

    def __init__(self, page: Page):
        self.page = page

    def open(self):

        self.page.goto(
            SMARTTENDER_URL,
            wait_until="load"
        )

        self.page.wait_for_timeout(2000)

    def search(self, keyword: str):

        search = self.page.get_by_role(
            "textbox",
            name="Для пошуку тендера введіть номер закупівлі"
        )

        search.click()
        search.fill("")
        search.press_sequentially(keyword, delay=60)
        search.press("Enter")

        self.page.wait_for_timeout(3000)

    def export_excel(self, filepath: Path):

        with self.page.expect_download() as download:
            self.page.get_by_text("Вивантажити в Excel").click()

        download.value.save_as(filepath)

        print(f"Файл збережено: {filepath}")
        self.page.wait_for_timeout(2000)