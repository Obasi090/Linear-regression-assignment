import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

df = pd.read_csv("student_scores.csv")

print("=== RAW DATA (first 5 rows) ===")
print(df.head())
print(f"\nTotal rows: {len(df)}")


X = df["Hours"].values
y = df["Scores"].values

slope, intercept, rvalue, pvalue, stderr = stats.linregress(X, y)

r_squared = rvalue ** 2

print("\n=== LINEAR REGRESSION RESULTS ===")
print(f"  Slope (m):      {slope:.4f}")
print(f"  Intercept (b):  {intercept:.4f}")
print(f"  R² score:       {r_squared:.4f}")
print(f"  P-value:        {pvalue:.6f}")

print("\n=== WHAT THIS MEANS ===")
print(f"  Equation:  Score = {slope:.2f} * Hours + {intercept:.2f}")
print(f"  → For every 1 extra hour studied, the score goes up by ~{slope:.1f} points.")
print(f"  → R² of {r_squared:.2f} means the model explains {r_squared*100:.1f}% of the score variation.")
print(f"  → P-value of {pvalue:.6f} means the relationship IS statistically significant.")


hours_to_predict = 6.5
predicted_score = slope * hours_to_predict + intercept

print(f"\n=== PREDICTION ===")
print(f"  If a student studies {hours_to_predict} hours,")
print(f"  predicted score = {slope:.2f} × {hours_to_predict} + {intercept:.2f}")
print(f"                  = {predicted_score:.2f}")


regression_line = slope * X + intercept

plt.figure(figsize=(8, 5))

plt.scatter(X, y, color="steelblue", label="Actual Data", zorder=5)

plt.plot(X, regression_line, color="tomato", linewidth=2, label="Regression Line")

plt.scatter(hours_to_predict, predicted_score, color="green", s=100,
            zorder=6, label=f"Prediction at {hours_to_predict}hrs → {predicted_score:.1f}")


plt.title("Student Study Hours vs Exam Scores\n(Linear Regression)")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("regression_plot.png", dpi=150)
plt.show()
print("\nPlot saved as regression_plot.png")