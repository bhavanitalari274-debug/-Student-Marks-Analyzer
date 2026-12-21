# Student Marks Analyzer

A beginner-friendly Data Science project using Python, Pandas and Matplotlib.

## Objective

Analyze student marks, calculate totals and averages, assign grades, find the highest scorer, and visualize class performance.

## Features

- Read marks from a CSV file.
- Calculate total marks, average and grade.
- Find pass/fail results and highest scorer(s).
- Display class summary in the terminal.
- Export analyzed marks to a CSV file and create two bar charts.

## Project files

| File | Purpose |
| --- | --- |
| main.py | Python program |
| marks.csv | Fictional sample student data |
| requirements.txt | Required Python packages |
| .gitignore | Excludes generated outputs, virtual environments and local secrets |
| README.md | Project documentation |

## How to run

Install Python 3.10 or newer. Open this project folder in VS Code. Open **Terminal > New Terminal** and run:

```bash
python -m pip install -r requirements.txt
python main.py
```

If the `python` command does not work on Windows, try `py` instead.

The program prints a summary and creates:
- `output/results.csv` — calculated marks and grades
- `output/marks_chart.png` — student averages and subject averages

## Sample grading rules

Marks are out of 100 for each subject. A student passes only if every subject has at least 35 marks. A failed student receives F regardless of their average.

| Average (%) | Grade (if passed) |
| --- | --- |
| 90 and above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| Below 60 | D |

These are example grading rules, not an official college grading policy.

## Upload to GitHub

1. Create an empty repository called Student-Marks-Analyzer on GitHub. Do not initialize it with a README, license or .gitignore.
2. Copy the HTTPS repository URL.
3. In the VS Code terminal inside the extracted project folder, run:

```bash
git init
git status
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Student-Marks-Analyzer.git
git push -u origin main
```

Replace YOUR-USERNAME with your GitHub username. If this is your first Git commit, configure your name and email before committing using `git config --global user.name "Your Name"` and `git config --global user.email "your-email@example.com"`.

## Future improvements

Try adding new students, subjects, a search feature or a student performance dashboard.
