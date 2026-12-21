"""Analyze student marks using Pandas and Matplotlib."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
SUBJECTS = ["Python", "SQL", "Statistics"]
PASS_MARK = 35


def calculate_grade(average, passed):
    if not passed:
        return "F"
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    return "D"


def analyze_marks(data):
    """Calculate totals, averages, results and grades."""
    data = data.copy()
    data["Total"] = data[SUBJECTS].sum(axis=1)
    data["Average"] = data[SUBJECTS].mean(axis=1).round(2)
    passed = data[SUBJECTS].ge(PASS_MARK).all(axis=1)
    data["Result"] = passed.map({True: "Pass", False: "Fail"})
    data["Grade"] = [
        calculate_grade(average, is_passed)
        for average, is_passed in zip(data["Average"], passed)
    ]
    return data


def create_charts(results, output_folder):
    """Save comparison charts to a PNG file."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    colors = ["#32816e" if result == "Pass" else "#c85a54"
              for result in results["Result"]]
    bars = axes[0].bar(results["Name"], results["Average"], color=colors)
    axes[0].bar_label(bars, fmt="%.1f", padding=3)
    axes[0].set_title("Student average marks")
    axes[0].set_ylabel("Average marks (%)")
    axes[0].set_ylim(0, 110)
    axes[0].tick_params(axis="x", rotation=25)

    subject_average = results[SUBJECTS].mean()
    bars = axes[1].bar(subject_average.index, subject_average.values,
                       color="#567ab4")
    axes[1].bar_label(bars, fmt="%.1f", padding=3)
    axes[1].set_title("Average marks by subject")
    axes[1].set_ylabel("Average marks (%)")
    axes[1].set_ylim(0, 110)

    fig.tight_layout()
    fig.savefig(output_folder / "marks_chart.png", dpi=150)
    plt.close(fig)


def main():
    marks = pd.read_csv(PROJECT_DIR / "marks.csv")
    marks[SUBJECTS] = marks[SUBJECTS].apply(pd.to_numeric, errors="raise")
    if marks.empty or marks[SUBJECTS].isna().any().any():
        raise ValueError("Enter marks for every student and subject.")
    if not marks[SUBJECTS].ge(0).all().all() or not marks[SUBJECTS].le(100).all().all():
        raise ValueError("Marks must be between 0 and 100.")

    results = analyze_marks(marks)
    print("\nSTUDENT MARKS ANALYZER\n")
    print(results.to_string(index=False))
    print("\nCLASS SUMMARY")
    print(f"Number of students: {len(results)}")
    print(f"Class average: {results['Average'].mean():.2f}%")
    print(f"Pass: {(results['Result'] == 'Pass').sum()}")
    print(f"Fail: {(results['Result'] == 'Fail').sum()}")

    highest = results["Total"].max()
    toppers = results.loc[results["Total"] == highest, "Name"]
    print(f"Highest total: {highest}/{100 * len(SUBJECTS)}")
    print(f"Topper(s): {', '.join(toppers)}")

    output_folder = PROJECT_DIR / "output"
    output_folder.mkdir(exist_ok=True)
    results.to_csv(output_folder / "results.csv", index=False)
    create_charts(results, output_folder)
    print("\nResults and charts saved to the output folder.")


if __name__ == "__main__":
    main()
