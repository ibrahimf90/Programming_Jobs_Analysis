import sqlite3
import csv
import statistics
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

query = """
SELECT job_title_short, salary_year_avg
FROM jobs
WHERE salary_year_avg IS NOT NULL
AND job_title_short IS NOT NULL
"""

rows = conn.execute(query).fetchall()
conn.close()

salary_data = {}

for category, salary in rows:
    salary_data.setdefault(category, []).append(salary)

results = []

for category, salaries in salary_data.items():
    results.append({
        "Job Category": category,
        "Salary Records": len(salaries),
        "Average Salary": round(statistics.mean(salaries), 2),
        "Median Salary": round(statistics.median(salaries), 2),
        "Minimum Salary": round(min(salaries), 2),
        "Maximum Salary": round(max(salaries), 2)
    })

results.sort(key=lambda x: x["Average Salary"], reverse=True)

print("\nANNUAL SALARY ANALYSIS")
print("=" * 100)

for row in results:
    print(
        f"{row['Job Category']:<30}"
        f"Count: {row['Salary Records']:>6,} | "
        f"Average: {row['Average Salary']:>12,.2f} | "
        f"Median: {row['Median Salary']:>12,.2f}"
    )

output_file = OUTPUT_DIR / "salary_analysis.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nAnalysis completed!")
print(f"Results saved to: {output_file}")