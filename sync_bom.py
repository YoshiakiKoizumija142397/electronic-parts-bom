import csv
import json
from pathlib import Path

CSV_PATH = Path("bom.csv")
JSON_PATH = Path("bom.json")


def main():
  # utf-8-sig で読み込むため、万一 Excel 等で BOM が付いても安全に処理できます
  with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

  for row in rows:
    if row.get("No", "").isdigit():
      row["No"] = int(row["No"])

  # UTF-8（BOMなし）・LF改行で書き出し
  with JSON_PATH.open("w", encoding="utf-8", newline="\n") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)
    f.write("\n")

  print(f"Synced {len(rows)} items -> {JSON_PATH}")


if __name__ == "__main__":
  main()
