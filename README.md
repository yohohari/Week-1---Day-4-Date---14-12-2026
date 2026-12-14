

# Week 1 - Day 4: Python & Data Engineering

## Project Overview

This project covers Python data visualization, terminal commands, VS Code debugging, Jupyter Notebook, Git and GitHub workflow, and Employee Data Analysis.

The main objective is to understand how to work with datasets, create visualizations, manage projects using Git, and perform basic data analysis using Python.

---

# First Half

## Task 1: Charts with Matplotlib

### Objective
Create different types of charts using Matplotlib with the `employees.csv` dataset from Day 3.

### Requirements

1. **Bar Chart**
   - Display the average salary per department.
   - Add chart title and axis labels.
   - Display values on the bars.

2. **Histogram**
   - Display the salary distribution.
   - Use 5 bins.

3. **Scatter Plot**
   - Compare employee ID vs salary.
   - Use different colours for each department.
   - Add a legend.

4. **Line Chart**
   - Display monthly sales from January to June.
   - Sales values: 12, 15, 14, 18, 22, 25.
   - Add markers to the line chart.

### Libraries Used

- Python
- Pandas
- Matplotlib

### Output Files

- bar_chart.png
- histogram.png
- scatter_plot.png
- line_chart.png
- charts.py

### Submission

Submit all four PNG chart images and the Python script.

### Bonus Challenge

Use `plt.subplots(2, 2)` to display all four charts in a single figure.

---

## Task 2: Git and GitHub Workflow

### Objective
Understand Git and GitHub version control workflow.

### Requirements

1. Create a GitHub repository named `ai-training-week1`.
2. Clone the repository to the local system.
3. Create a `.gitignore` file.
4. Add the following entries to `.gitignore`:

   - `.env`
   - `__pycache__/`
   - `.venv/`
   - `*.log`

5. Create a new branch named `feature/add-charts`.
6. Add the chart script and commit the changes.
7. Push the branch to GitHub.
8. Open a Pull Request.
9. Merge the Pull Request into the main branch.
10. Create a deliberate merge conflict in README.md using two branches.
11. Resolve the merge conflict and merge the branches.
12. Run `git log --oneline --graph` and take a screenshot.

### Important Git Commands

```bash
git init
git clone <repository-url>
git add .
git commit -m "Add matplotlib charts"
git push
git pull
git branch
git checkout -b feature/add-charts
git merge main
git log --oneline --graph
```

### Submission

- GitHub repository link
- Pull Request link
- Git graph screenshot

---

# Second Half

## Task 1: Terminal, VS Code and Jupyter

### Objective
Learn terminal commands, VS Code setup, Python debugging, and Jupyter Notebook.

### 1. Terminal Commands

Create the following folder structure:

```text
project/
├── data/
├── notebooks/
└── reports/
```

Practise the following terminal commands:

| Command | Description |
|---|---|
| mkdir | Create a folder |
| ls | List files and folders |
| cd | Change directory |
| cp | Copy files |
| mv | Move or rename files |
| rm | Remove files |
| grep | Search text in files |

### 2. Grep Command

Execute:

```bash
grep -i "chennai" employees.csv
```

**Explanation:**

- `grep` searches for specific text in a file.
- `-i` ignores uppercase and lowercase differences.
- `chennai` is the search keyword.
- `employees.csv` is the input file.

The command displays all rows containing Chennai, regardless of capitalization.

### 3. VS Code Setup

Install the following extensions:

- Python
- Pylance

Complete the following steps:

1. Select the Python interpreter.
2. Create and open a Python file.
3. Add a breakpoint inside a loop.
4. Run the VS Code debugger.
5. Observe how the program executes line by line.

### 4. Jupyter Notebook

Create a Jupyter Notebook with Markdown headings.

Perform a performance comparison between:

- List Comprehension
- For Loop

Use the `%timeit` magic command to measure execution time.

Example:

```python
numbers = list(range(1000))

%timeit [x * 2 for x in numbers]

%timeit [x * 2 for x in numbers]
```

Export the notebook into a Python script:

```bash
jupyter nbconvert --to script filename.ipynb
```

### 5. Notebook vs Python File

1. Jupyter Notebook is useful for data analysis and experimentation.
2. It allows us to execute code cell by cell.
3. Python `.py` files are useful for writing reusable programs.
4. Python files are suitable for larger projects and production applications.

### Submission

- Terminal screenshot
- Jupyter Notebook (.ipynb)
-
