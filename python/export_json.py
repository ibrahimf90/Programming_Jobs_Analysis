import csv
import json
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

source_dir = project_dir / "outputs" / "python"
target_dir = project_dir / "website" / "data"

target_dir.mkdir(parents=True, exist_ok=True)

for csv_file in source_dir.glob("*.csv"):
    json_file = target_dir / f"{csv_file.stem}.json"

    with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print(f"Exported: {json_file.name} ({len(data)} rows)")

print("\nJSON export completed successfully!")