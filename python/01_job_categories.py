import sqlite3
import csv
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Connect to database
conn = sqlite3.connect(DB_PATH)

# Analyze job categories
query = """
SELECT
    job_title_short,
    COUNT(*) AS total_jobs
FROM jobs
WHERE job_title_short IS NOT NULL
GROUP BY job_title_short
ORDER BY total_jobs DESC;
"""

results = conn.execute(query).fetchall()
conn.close()

# Display results
print("\nJOB POSTINGS BY CATEGORY")
print("=" * 45)

for category, total in results:
    print(f"{category:<30} {total:>10,}")

# Export results
output_file = OUTPUT_DIR / "job_category_counts.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Job Category", "Total Jobs"])
    writer.writerows(results)

print("\nAnalysis completed!")
print(f"Results saved to: {output_file}")