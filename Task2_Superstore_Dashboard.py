# Task 3 : Customer Cohort & Churn Analytics
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- 1. Load Data ---
# الحل: استخدمنا os.path للبحث عن الملف في نفس مجلد السكريبت تلقائياً
current_folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_folder, "telco_customer_churn.csv")

df = pd.read_csv(file_path)

# --- 2. Basic Info ---
print("Dataset Info:")
print(df.info())
print("\nMissing Values:\n", df.isnull().sum())

# --- 3. Baseline Churn Rate ---
df['Churn_Binary'] = df['Churn'].apply(lambda x: 1 if x == 'Yes' else 0)
baseline_churn_rate = df['Churn_Binary'].mean() * 100
print(f"\nBaseline Churn Rate: {baseline_churn_rate:.2f}%")

# --- 4. Tenure & Contract Analysis ---
bins = [0, 12, 24, 36, 48, 60, 72]
labels = ['0-12', '13-24', '25-36', '37-48', '49-60', '61-72']
df['Tenure_Cohort'] = pd.cut(df['tenure'], bins=bins, labels=labels, include_lowest=True)

tenure_churn = df.groupby('Tenure_Cohort', observed=False)['Churn_Binary'].mean() * 100
print("\nChurn Rate by Tenure Cohort (%):")
print(tenure_churn.round(2))

contract_churn = df.groupby('Contract')['Churn_Binary'].mean() * 100
print("\nChurn Rate by Contract Type (%):")
print(contract_churn.round(2))

# --- 5. High-Risk Segments ---
high_risk_segment = df[(df['InternetService'] == 'Fiber optic') & (df['TechSupport'] == 'No')]
high_risk_churn = high_risk_segment['Churn_Binary'].mean() * 100
print(f"\nChurn Rate for High-Risk Segment (Fiber Optic + No Tech Support): {high_risk_churn:.2f}%")

fiber_with_support = df[(df['InternetService'] == 'Fiber optic') & (df['TechSupport'] == 'Yes')]
with_support_churn = fiber_with_support['Churn_Binary'].mean() * 100
print(f"Churn Rate for Fiber Optic WITH Tech Support: {with_support_churn:.2f}%")

# --- 6. Churn Heatmap ---
services = ['PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
            'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']

churn_by_service = {}
for service in services:
    churn_by_service[service] = df.groupby(service)['Churn_Binary'].mean().dropna() * 100

service_churn_df = pd.DataFrame(churn_by_service).T

plt.figure(figsize=(12, 6))
sns.heatmap(service_churn_df, annot=True, cmap='Reds', fmt='.1f', cbar_kws={'label': 'Churn Rate %'})
plt.title('Churn Rate (%) by Service Tier', fontsize=14)
plt.xlabel('Service Option', fontsize=12)
plt.ylabel('Service Type', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()