import csv
import sqlite3

conn = sqlite3.connect("programming_jobs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    job_title_short TEXT,
    job_title TEXT,
    job_location TEXT,
    job_via TEXT,
    job_schedule_type TEXT,
    job_work_from_home TEXT,
    search_location TEXT,
    job_posted_date TEXT,
    job_no_degree_mention TEXT,
    job_health_insurance TEXT,
    job_country TEXT,
    salary_rate TEXT,
    salary_year_avg REAL,
    salary_hour_avg REAL,
    company_name TEXT,
    job_skills TEXT,
    job_type_skills TEXT
)
""")

with open("data_jobs.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames

    placeholders = ", ".join(["?"] * len(columns))
    query = f"INSERT INTO jobs VALUES ({placeholders})"

    batch = []
    total = 0

    for row in reader:
        values = []

        for col in columns:
            value = row[col]

            if value == "":
                value = None
            elif col in ("salary_year_avg", "salary_hour_avg"):
                value = float(value)

            values.append(value)

        batch.append(values)

        if len(batch) == 5000:
            cursor.executemany(query, batch)
            total += len(batch)
            batch.clear()
            print(f"Imported: {total:,}")

    if batch:
        cursor.executemany(query, batch)
        total += len(batch)

conn.commit()
conn.close()

print(f"\nImport completed! Total rows: {total:,}")