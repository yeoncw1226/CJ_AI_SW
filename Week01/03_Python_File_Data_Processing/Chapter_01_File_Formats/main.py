from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

input_file = DATA_DIR / "goodEmployee.csv"
output_file = OUTPUT_DIR / "result.csv"

with open(input_file, "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    data = list(reader)

with open(output_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

print("저장 완료")
