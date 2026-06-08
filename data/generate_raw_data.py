import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)
n = 1000

# Base features
age = np.random.randint(18, 60, n)
department = np.random.choice(["Sales", "Research & Development", "Human Resources"], n, p=[0.35, 0.55, 0.10])
job_role = np.random.choice(
    ["Sales Executive", "Research Scientist", "Laboratory Technician", "Manager", "HR"],
    n
)
monthly_income = np.random.randint(2000, 20000, n)
overtime = np.random.choice(["Yes", "No"], n, p=[0.28, 0.72])
years_at_company = np.random.randint(0, 21, n)
job_satisfaction = np.random.randint(1, 5, n)   # 1 to 4
work_life_balance = np.random.randint(1, 5, n)  # 1 to 4
distance_from_home = np.random.randint(1, 31, n)
num_companies_worked = np.random.randint(0, 10, n)
gender = np.random.choice(["Male", "Female"], n)
marital_status = np.random.choice(["Single", "Married", "Divorced"], n)

# Create attrition probability with realistic logic
base = 0.08
prob = (
    base
    + 0.12 * (overtime == "Yes").astype(int)
    + 0.08 * (job_satisfaction <= 2).astype(int)
    + 0.06 * (work_life_balance <= 2).astype(int)
    + 0.05 * (years_at_company <= 2).astype(int)
    + 0.03 * (monthly_income < 4000).astype(int)
)
prob = np.clip(prob, 0.02, 0.75)

attrition = np.where(np.random.rand(n) < prob, "Yes", "No")

df = pd.DataFrame({
    "Age": age,
    "Attrition": attrition,
    "Department": department,
    "JobRole": job_role,
    "MonthlyIncome": monthly_income,
    "OverTime": overtime,
    "YearsAtCompany": years_at_company,
    "JobSatisfaction": job_satisfaction,
    "WorkLifeBalance": work_life_balance,
    "DistanceFromHome": distance_from_home,
    "NumCompaniesWorked": num_companies_worked,
    "Gender": gender,
    "MaritalStatus": marital_status
})

# Save to raw folder
raw_dir = Path(r"E:\Udemy\HR Project\data\raw")
raw_dir.mkdir(parents=True, exist_ok=True)

output_file = raw_dir / "HR_Employee_Attrition.csv"
df.to_csv(output_file, index=False)

print(f"Raw data created: {output_file}")
print("Shape:", df.shape)
print("Attrition rate:", round((df['Attrition'] == 'Yes').mean() * 100, 2), "%")