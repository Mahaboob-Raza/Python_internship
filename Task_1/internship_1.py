import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load your CSV
data = pd.read_csv("Student.csv")

# Show first rows
print(data.head())

# Basic statistics
print("\nAverage:\n", data.mean(numeric_only=True))
print("\nMax:\n", data.max(numeric_only=True))
print("\nMin:\n", data.min(numeric_only=True))

# Bar chart of averages
avg_scores = data.mean(numeric_only=True)
avg_scores.plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title("Average per Column")
plt.ylabel("Value")
plt.show()

# Scatter plot - example using first two numeric columns
numeric_cols = data.select_dtypes(include=['float64', 'int64']).columns
if len(numeric_cols) >= 2:
    plt.scatter(data[numeric_cols[0]], data[numeric_cols[1]], color='red')
    plt.title(f"{numeric_cols[0]} vs {numeric_cols[1]}")
    plt.xlabel(numeric_cols[0])
    plt.ylabel(numeric_cols[1])
    plt.show()

# Heatmap of correlation
plt.figure(figsize=(6,4))
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()
