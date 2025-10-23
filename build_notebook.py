import nbformat as nbf

# Kreiramo novi notebook
nb = nbf.v4.new_notebook()

# Markdown uvod
nb.cells.append(nbf.v4.new_markdown_cell(
    "# AI & People Compliance Dashboard\nSimulated HR dataset, KPIs, visualizations and a Linear Regression model."
))

# 1) Imports
nb.cells.append(nbf.v4.new_code_cell(
"""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

sns.set(style='whitegrid')
%matplotlib inline"""
))

# 2) Load CSVs
nb.cells.append(nbf.v4.new_code_cell(
"""employees = pd.read_csv('data/employees.csv')
training = pd.read_csv('data/training.csv')
performance = pd.read_csv('data/performance.csv')

print('Files loaded:')
print(employees.shape, training.shape, performance.shape)
display(employees.head())"""
))

# 3) Merge & HR_ROI
nb.cells.append(nbf.v4.new_code_cell(
"""data = employees.merge(training, on='EmployeeID').merge(performance, on='EmployeeID')
data['HR_ROI'] = 0.3*data['TrainingHours'] + 0.4*data['PerformanceScore'] + 0.3*data['ComplianceScore']

print('Merged data shape:', data.shape)
display(data.head())"""
))

# 4) Stats & missing
nb.cells.append(nbf.v4.new_code_cell(
"""display(data.describe(include='all'))
print('\\nMissing values per column:')
print(data.isna().sum())"""
))

# 5) HR_ROI histogram
nb.cells.append(nbf.v4.new_code_cell(
"""plt.figure(figsize=(10,5))
sns.histplot(data['HR_ROI'], bins=30, kde=True)
plt.title('Distribution of HR ROI')
plt.xlabel('HR ROI')
plt.show()"""
))

# 6) Boxplot po Department
nb.cells.append(nbf.v4.new_code_cell(
"""plt.figure(figsize=(10,5))
sns.boxplot(x='Department', y='HR_ROI', data=data)
plt.title('HR ROI by Department')
plt.show()"""
))

# 7) Linear Regression
nb.cells.append(nbf.v4.new_code_cell(
"""X = data[['TrainingHours', 'PerformanceScore', 'ComplianceScore']]
y = data['HR_ROI']

model = LinearRegression()
model.fit(X, y)
data['Predicted_HR_ROI'] = model.predict(X)

print('R^2 score:', r2_score(y, data['Predicted_HR_ROI']))
print('MSE:', mean_squared_error(y, data['Predicted_HR_ROI']))"""
))

# 8) Predicted vs Actual scatter
nb.cells.append(nbf.v4.new_code_cell(
"""plt.figure(figsize=(10,5))
sns.scatterplot(x='HR_ROI', y='Predicted_HR_ROI', data=data)
plt.plot([data['HR_ROI'].min(), data['HR_ROI'].max()],
         [data['HR_ROI'].min(), data['HR_ROI'].max()], 'r--')
plt.title('Predicted vs Actual HR ROI')
plt.xlabel('Actual HR ROI')
plt.ylabel('Predicted HR ROI')
plt.show()"""
))

# 9) Top 5 employees
nb.cells.append(nbf.v4.new_code_cell(
"""top5 = data[['EmployeeID','Name','Department','Predicted_HR_ROI']].sort_values(by='Predicted_HR_ROI', ascending=False).head()
print('Top 5 employees by predicted HR ROI:')
display(top5)"""
))

# Snimanje notebooka
with open("people_compliance_dashboard.ipynb", "w") as f:
    nbf.write(nb, f)

print("Notebook successfully created: people_compliance_dashboard.ipynb")
