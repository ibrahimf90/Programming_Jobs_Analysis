import sqlite3
import csv
import ast
from collections import defaultdict, Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "programming_jobs.db"
OUTPUT_DIR = BASE_DIR / "outputs" / "python"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

query = """
SELECT job_title_short, job_skills
FROM jobs
WHERE job_title_short IN (
    'Data Analyst',
    'Data Engineer',
    'Data Scientist',
    'Business Analyst',
    'Software Engineer',
    'Senior Data Engineer',
    'Senior Data Scientist',
    'Senior Data Analyst',
    'Machine Learning Engineer',
    'Cloud Engineer'
)
AND job_skills IS NOT NULL
AND job_skills != ''
"""

cursor = conn.execute(query)

skill_counts = defaultdict(Counter)

for category, skills_text in cursor:
    try:
        skills = ast.literal_eval(skills_text)

        if isinstance(skills, list):
            unique_skills = {
                skill.strip().lower()
                for skill in skills
                if isinstance(skill, str) and skill.strip()
            }

            skill_counts[category].update(unique_skills)

    except (ValueError, SyntaxError):
        continue

conn.close()

results = []

print("\nTOP 10 SKILLS BY JOB CATEGORY")
print("=" * 70)

for category in sorted(skill_counts):
    top_skills = skill_counts[category].most_common(10)

    print(f"\n{category}")
    print("-" * 50)

    for skill, count in top_skills:
        print(f"{skill:<25} {count:>10,} job postings")
        results.append([category, skill, count])

output_file = OUTPUT_DIR / "skills_by_category.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Job Category", "Skill", "Job Postings"])
    writer.writerows(results)

print("\nAnalysis completed!")
print(f"Results saved to: {output_file}")