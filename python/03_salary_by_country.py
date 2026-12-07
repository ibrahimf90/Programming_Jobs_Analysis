import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    job_country,
    COUNT(*) AS salary_records,
    ROUND(AVG(salary_year_avg), 2) AS average_salary,
    ROUND(
        (SELECT AVG(salary_year_avg)
         FROM jobs AS j2
         WHERE j2.job_country = j1.job_country
         AND j2.salary_year_avg IS NOT NULL),
        2
    ) AS mean_salary
FROM jobs AS j1
WHERE salary_year_avg IS NOT NULL
AND job_country IS NOT NULL
GROUP BY job_country
HAVING COUNT(*) >= 30
ORDER BY average_salary DESC;
"""

results = conn.execute(query).fetchall()
conn.close()

print("\nANNUAL SALARIES BY COUNTRY")
print("=" * 90)

for country, count, average, median_placeholder in results:
    print(
        f"{country:<25}"
        f"Records: {count:>6,} | "
        f"Average: {average:>12,.2f}"
    )

output_file = OUTPUT_DIR / "salary_by_country.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Country", "Salary Records", "Average Salary"])
    writer.writerows([(r[0], r[1], r[2]) for r in results])

print("\nAnalysis completed!")
print(f"Results saved to: {output_file}")