from pathlib import Path

import pandas as pd

from config import DOWNLOAD_DIR, OUTPUT_DIR


class Analyzer:

    def merge_excels(self):

        files = sorted(DOWNLOAD_DIR.glob("*.xlsx"))

        if not files:
            print("Excel файли не знайдено.")
            return

        dataframes = []

        for file in files:

            print(f"Читаємо {file.name}")

            try:

                df = pd.read_excel(
                    file,
                    engine="openpyxl",
                    header=1
                )

            except Exception as e:

                print(f"\n❌ Помилка у файлі: {file.name}")
                print(e)

                continue

            df["Keyword"] = file.stem

            dataframes.append(df)

        if not dataframes:
            print("Не вдалося прочитати жодного Excel.")
            return

        merged = pd.concat(
            dataframes,
            ignore_index=True
        )

        merged = merged.drop_duplicates()

        output_file = OUTPUT_DIR / "merged.xlsx"

        merged.to_excel(
            output_file,
            index=False
        )

        print(f"\n✅ Збережено: {output_file}")
        print(f"✅ Рядків: {len(merged)}")