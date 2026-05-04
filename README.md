# Linear Regression Analysis — Student Study Hours vs Exam Scores

A Python assignment that loads a CSV dataset and performs linear regression
analysis to find the relationship between how long a student studies and
their resulting exam score.

---

## What It Does

- Loads student data from a CSV file using **Pandas**
- Runs linear regression using **SciPy** (`stats.linregress`)
- Prints the slope, intercept, R² score, and p-value with plain explanations
- Predicts an exam score for a given number of study hours
- Plots the data points and the regression line using **Matplotlib**

---

## Project Structure
projectfolder/
│
├── main.py                # Main script — run this
├── student_scores.csv     # Dataset (Hours studied vs Exam scores)
└── README.md              # This file

## Dataset

The dataset contains 25 records with two columns:

| Column   | Description                        |
|----------|------------------------------------|
| `Hours`  | Number of hours a student studied  |
| `Scores` | Exam score the student received    |

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Obasi090/Linear-regression-assignment.git
cd linear-regression-assignment
```

**2. Install the required libraries**
```bash
pip install pandas scipy matplotlib
```

**3. Run the script**
```bash
python main.py
```

---

## Sample Output
=== LINEAR REGRESSION RESULTS ===
Slope (m):      9.7758
Intercept (b):  2.4837
R² score:       0.9529
P-value:        0.000000
=== WHAT THIS MEANS ===
Equation:  Score = 9.78 * Hours + 2.48
→ For every 1 extra hour studied, the score goes up by ~9.8 points.
→ R² of 0.95 means the model explains 95.3% of the score variation.
→ P-value of 0.000000 means the relationship IS statistically significant.
=== PREDICTION ===
If a student studies 6.5 hours,
predicted score = 9.78 × 6.5 + 2.48
= 66.03

---

## Key Concepts

- **Linear Regression** — finds the best-fit straight line through data points
- **Slope (m)** — how much the score increases per extra hour of study
- **Intercept (b)** — the predicted score when study hours = 0
- **R² Score** — how well the model fits the data (0 = poor, 1 = perfect)
- **P-value** — confirms whether the relationship is statistically real

---

## Requirements

- Python 3.x
- pandas
- scipy
- matplotlib

---

## Author

Obasi — Bincom Dev Center Python Assignment (Session 4)