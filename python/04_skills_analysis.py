import sqlite3
import csv
import ast
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

query = """
SELECT job_skills
FROM jobs
WHERE job_skills IS NOT NULL
AND job_skills != ''
"""

cursor = conn.execute(query)

skill_counts = Counter()

for (skills_text,) in cursor:
    try:
        skills = ast.literal_eval(skills_text)

        if isinstance(skills, list):
            unique_skills = {
                skill.strip().lower()
                for skill in skills
                if isinstance(skill, str) and skill.strip()
            }

            skill_counts.update(unique_skills)

    except (ValueError, SyntaxError):
        continue

conn.close()

top_skills = skill_counts.most_common(20)

print("\nTOP 20 MOST DEMANDED SKILLS")
print("=" * 60)

for skill, count in top_skills:
    print(f"{skill:<25} {count:>10,} job postings")

output_file = OUTPUT_DIR / "top_skills.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Skill", "Job Postings"])
    writer.writerows(top_skills)

print("\nAnalysis completed!")
print(f"Results saved to: {output_file}")