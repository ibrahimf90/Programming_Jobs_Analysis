# Programming Jobs Analysis

An end-to-end data analytics project analyzing **785,741 technology job postings from 2023** across 10 job categories. The project explores job market demand, salary information, technical skills, remote work, and employment types using Python, SQL, Excel, and JavaScript.

## Project Overview

The goal of this project is to explore the technology job market and identify patterns in job demand, salaries, and required technical skills.

The analysis covers the following 10 job categories:

- Data Analyst
- Data Engineer
- Data Scientist
- Business Analyst
- Software Engineer
- Senior Data Engineer
- Senior Data Scientist
- Senior Data Analyst
- Machine Learning Engineer
- Cloud Engineer

## Dataset

- **Source:** [Hugging Face – Jobs Skill Based Dataset](https://huggingface.co/datasets/ASNVS/jobs_skill_based)
- **Total records:** 785,741
- **Time period:** 2023
- **Job categories:** 10
- **Jobs with skill information:** 668,704
- **Annual salary records:** 22,003

The original dataset and SQLite database are not included in this repository because of their large file sizes.

## Tools & Technologies

| Tool         | Purpose                                   |
| ------------ | ----------------------------------------- |
| Python       | Data processing and analysis              |
| SQLite       | Data storage and SQL queries              |
| Excel        | Dashboard development and visualization   |
| HTML         | Website structure                         |
| CSS          | Website styling                           |
| JavaScript   | Interactive charts and data visualization |
| Chart.js     | Website charts                            |
| Git & GitHub | Version control and project hosting       |

## Analysis

The project includes the following analysis areas:

1. **Job Categories:** Distribution of job postings across the 10 categories.
2. **Salary Analysis:** Average, median, minimum, and maximum annual salaries by job category.
3. **Salary by Country:** Comparison of average salaries across countries.
4. **Skills Analysis:** Most frequently requested technical skills.
5. **Skills by Category:** Top technical skills for each job category.
6. **Work Arrangements:** Distribution of remote and non-remote positions.
7. **Job Schedule Types:** Distribution of employment schedule types.

Python scripts generate analysis results and export them as CSV files. These results are also exported to JSON for use on the interactive website.

## Key Findings

- **Data Analyst** has the highest number of postings, with 196,075 positions.
- **SQL** and **Python** are the most frequently requested technical skills.
- **AWS** and **Azure** are among the most frequently requested cloud technologies.
- Only **8.9%** of postings are classified as remote.
- Senior Data Scientist positions have the highest average annual salary among the analyzed categories.

## Project Structure

```text
Programming_Jobs_Analysis/
│
├── data/
│   └── raw/
│
├── database/
│
├── python/
│   ├── import_data.py
│   ├── 01_job_categories.py
│   ├── 02_salary_analysis.py
│   ├── 03_salary_by_country.py
│   ├── 04_skills_analysis.py
│   ├── 05_skills_by_category.py
│   ├── 06_work_arrangements.py
│   └── export_json.py
│
├── outputs/
│   └── python/
│
├── excel/
│   └── Programming_Jobs_Dashboard.xlsx
│
├── website/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── data/
│
├── README.md
└── .gitignore
```

## Project Deliverables

### 1. Python Analysis

Independent Python scripts that query the SQLite database, perform analysis, display results, and export CSV files.

### 2. Excel Dashboard

An interactive Excel dashboard presenting job demand, salary insights, technical skills, and work arrangements.

### 3. Interactive Website

A web-based dashboard built with HTML, CSS, JavaScript, and Chart.js to visualize the project findings.

### Live Website

[View Interactive Dashboard](https://programming-jobs-analysis.netlify.app/)


## Limitations

- All job postings in this dataset are from 2023; this project does not provide year-over-year comparisons.
- Salary information is available only for a subset of job postings.
- The dataset does not clearly establish the currency for all salary records. Therefore, salary values are presented without assuming a specific currency.
- Country salary comparisons should be interpreted with caution.
- Job schedule labels contain inconsistent and combined values in the original dataset.

## Author

**Ibrahim Fayyad**

Data Analytics Project | 2023

[GitHub Repository](https://github.com/ibrahimf90/Programming_Jobs_Analysis) · [Portfolio](https://ibrahimf90.netlify.app)
