from config import DOWNLOAD_DIR, HEADLESS, KEYWORDS

from src.browser import Browser
from src.exporter import Exporter
from src.analyzer import Analyzer


def main():

    with Browser(headless=HEADLESS) as browser:

        exporter = Exporter(browser.page)

        exporter.open()

        for keyword in KEYWORDS:

            print(f"\n=== {keyword} ===")

            exporter.search(keyword)

            exporter.export_excel(
                DOWNLOAD_DIR / f"{keyword}.xlsx"
            )

        print("\n=== Об'єднання Excel ===")

        analyzer = Analyzer()

        analyzer.merge_excels()

        input("\nНатисніть Enter для завершення...")


if __name__ == "__main__":
    main()