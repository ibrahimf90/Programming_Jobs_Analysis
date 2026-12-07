import sqlite3
import csv
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# Remote work analysis
remote_query = """
SELECT job_work_from_home, COUNT(*)
FROM jobs
GROUP BY job_work_from_home
ORDER BY COUNT(*) DESC
"""

remote_results = conn.execute(remote_query).fetchall()

# Job schedule analysis
schedule_query = """
SELECT job_schedule_type
FROM jobs
WHERE job_schedule_type IS NOT NULL
AND job_schedule_type != ''
"""

schedule_results = conn.execute(schedule_query).fetchall()

conn.close()

schedule_counts = Counter()

for (schedule_text,) in schedule_results:
    schedules = {
        item.strip()
        for item in schedule_text.split(",")
        if item.strip()
    }
    schedule_counts.update(schedules)

# Display results
print("\nREMOTE WORK ANALYSIS")
print("=" * 50)

for work_type, count in remote_results:
    label = work_type if work_type else "Not specified"
    print(f"{label:<25} {count:>12,}")

print("\nJOB SCHEDULE TYPES")
print("=" * 50)

for schedule, count in schedule_counts.most_common():
    print(f"{schedule:<25} {count:>12,}")

# Save results
remote_file = OUTPUT_DIR / "remote_work.csv"

with open(remote_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Work From Home", "Job Postings"])

    for work_type, count in remote_results:
        label = work_type if work_type else "Not specified"
        writer.writerow([label, count])

schedule_file = OUTPUT_DIR / "job_schedule_types.csv"

with open(schedule_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Schedule Type", "Job Postings"])
    writer.writerows(schedule_counts.most_common())

print("\nAnalysis completed!")
print(f"Remote work results saved to: {remote_file}")
print(f"Schedule results saved to: {schedule_file}")