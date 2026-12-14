"""Generate a 2x2 dashboard combining all four analytics charts."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def create_charts(data_path: Path, output_path: Path) -> None:
    """Plot bar, histogram, scatter, and line charts onto a single 2x2 figure."""
    df = pd.read_csv(data_path)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Employee & Sales Analytics Dashboard", fontsize=16, fontweight="bold")

    # 1. Bar Chart - Average Salary per Department
    ax_bar = axes[0, 0]
    avg_salary = df.groupby("department")["salary"].mean()
    bars = ax_bar.bar(avg_salary.index, avg_salary.values, color="skyblue", edgecolor="black")
    ax_bar.set_title("Average Salary per Department")
    ax_bar.set_xlabel("Department")
    ax_bar.set_ylabel("Average Salary")
    ax_bar.set_ylim(0, avg_salary.max() * 1.12)
    for bar in bars:
        height = bar.get_height()
        ax_bar.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:.2f}",
            ha="center",
            va="bottom",
        )

    # 2. Histogram - Salary Distribution
    ax_hist = axes[0, 1]
    ax_hist.hist(df["salary"], bins=5, color="orange", edgecolor="black")
    ax_hist.set_title("Salary Distribution")
    ax_hist.set_xlabel("Salary")
    ax_hist.set_ylabel("Frequency")

    # 3. Scatter Plot - Employee ID vs Salary
    ax_scatter = axes[1, 0]
    for department in df["department"].unique():
        dept_data = df[df["department"] == department]
        ax_scatter.scatter(dept_data["id"], dept_data["salary"], label=department, s=70)
    ax_scatter.set_title("Employee ID vs Salary")
    ax_scatter.set_xlabel("Employee ID")
    ax_scatter.set_ylabel("Salary")
    ax_scatter.legend(title="Department")

    # 4. Line Chart - Monthly Sales
    ax_line = axes[1, 1]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    sales = [12, 15, 14, 18, 22, 25]
    ax_line.plot(months, sales, marker="o", color="green", linestyle="-", linewidth=2)
    ax_line.set_title("Monthly Sales")
    ax_line.set_xlabel("Month")
    ax_line.set_ylabel("Sales")
    ax_line.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(output_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    output = base_dir / "charts_overview.png"
    create_charts(base_dir / "employees.csv", output)
    print(f"Combined 2x2 chart figure saved to {output.name}")
