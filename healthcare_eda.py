# ============================================================
#  Healthcare Dataset - Exploratory Data Analysis (EDA)
#  Tools: Python, Pandas, Matplotlib, Seaborn
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'figure.dpi': 150, 'font.family': 'DejaVu Sans'})

# ============================================================
# STEP 1 — LOAD DATA
# ============================================================
df = pd.read_csv("healthcare_dataset.csv")
print("=" * 55)
print("STEP 1: Raw Data Overview")
print("=" * 55)
print(f"Shape      : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"Columns    : {df.columns.tolist()}")
print(f"\nFirst 3 rows:\n{df.head(3)}")

# ============================================================
# STEP 2 — DATA CLEANING
# ============================================================
print("\n" + "=" * 55)
print("STEP 2: Data Cleaning")
print("=" * 55)

# 2a. Standardise text columns (fix inconsistent casing)
text_cols = ['Name', 'Gender', 'Blood Type', 'Medical Condition',
             'Doctor', 'Hospital', 'Insurance Provider',
             'Admission Type', 'Medication', 'Test Results']
for col in text_cols:
    df[col] = df[col].str.strip().str.title()

# 2b. Parse dates
df['Date of Admission'] = pd.to_datetime(df['Date of Admission'])
df['Discharge Date']    = pd.to_datetime(df['Discharge Date'])

# 2c. Feature engineering — length of stay
df['Length of Stay'] = (df['Discharge Date'] - df['Date of Admission']).dt.days
df['Admission Year']  = df['Date of Admission'].dt.year
df['Admission Month'] = df['Date of Admission'].dt.month

# 2d. Remove negative billing amounts (data quality issue)
before = len(df)
df = df[df['Billing Amount'] >= 0].copy()
print(f"Removed {before - len(df)} rows with negative Billing Amount.")
print(f"Clean dataset: {len(df):,} rows")

# 2e. Missing values check
print(f"\nMissing values:\n{df.isnull().sum()}")

# ============================================================
# STEP 3 — EXPLORATORY DATA ANALYSIS
# ============================================================

# ── 3.1 Age Distribution ─────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df['Age'], bins=20, color='steelblue', edgecolor='white')
ax.set_title('Age Distribution of Patients', fontsize=14, fontweight='bold')
ax.set_xlabel('Age')
ax.set_ylabel('Number of Patients')
plt.tight_layout()
plt.savefig('chart1_age_distribution.png')
plt.close()
print("\nSaved: chart1_age_distribution.png")

# ── 3.2 Medical Condition Counts ─────────────────────────────
cond_counts = df['Medical Condition'].value_counts()
fig, ax = plt.subplots(figsize=(8, 4))
bars = ax.barh(cond_counts.index, cond_counts.values, color=sns.color_palette("muted", len(cond_counts)))
ax.set_title('Patient Count by Medical Condition', fontsize=14, fontweight='bold')
ax.set_xlabel('Number of Patients')
for bar in bars:
    ax.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
            f'{int(bar.get_width()):,}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('chart2_medical_conditions.png')
plt.close()
print("Saved: chart2_medical_conditions.png")

# ── 3.3 Average Billing by Medical Condition ─────────────────
avg_billing = df.groupby('Medical Condition')['Billing Amount'].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4))
bars = ax.bar(avg_billing.index, avg_billing.values, color=sns.color_palette("coolwarm", len(avg_billing)))
ax.set_title('Average Billing Amount by Medical Condition', fontsize=14, fontweight='bold')
ax.set_ylabel('Avg Billing Amount ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f'${bar.get_height():,.0f}', ha='center', fontsize=8)
plt.xticks(rotation=20, ha='right')
plt.tight_layout()
plt.savefig('chart3_billing_by_condition.png')
plt.close()
print("Saved: chart3_billing_by_condition.png")

# ── 3.4 Admission Type Distribution ──────────────────────────
adm_counts = df['Admission Type'].value_counts()
colors = ['#4C72B0', '#DD8452', '#55A868']
fig, ax = plt.subplots(figsize=(5, 5))
ax.pie(adm_counts.values, labels=adm_counts.index, autopct='%1.1f%%',
       colors=colors, startangle=140, wedgeprops={'edgecolor': 'white'})
ax.set_title('Admission Type Breakdown', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart4_admission_type.png')
plt.close()
print("Saved: chart4_admission_type.png")

# ── 3.5 Test Results by Admission Type ───────────────────────
ct = pd.crosstab(df['Admission Type'], df['Test Results'], normalize='index') * 100
fig, ax = plt.subplots(figsize=(8, 4))
ct.plot(kind='bar', ax=ax, colormap='Set2', edgecolor='white')
ax.set_title('Test Results % by Admission Type', fontsize=14, fontweight='bold')
ax.set_ylabel('Percentage (%)')
ax.set_xlabel('')
ax.legend(title='Test Result', bbox_to_anchor=(1.01, 1))
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('chart5_test_results_by_admission.png')
plt.close()
print("Saved: chart5_test_results_by_admission.png")

# ── 3.6 Avg Length of Stay by Condition ──────────────────────
avg_los = df.groupby('Medical Condition')['Length of Stay'].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(avg_los.index, avg_los.values, color=sns.color_palette("pastel", len(avg_los)))
ax.set_title('Average Length of Stay by Medical Condition', fontsize=14, fontweight='bold')
ax.set_ylabel('Avg Days')
for i, v in enumerate(avg_los.values):
    ax.text(i, v + 0.1, f'{v:.1f}d', ha='center', fontsize=9)
plt.xticks(rotation=20, ha='right')
plt.tight_layout()
plt.savefig('chart6_length_of_stay.png')
plt.close()
print("Saved: chart6_length_of_stay.png")

# ── 3.7 Insurance Provider Distribution ──────────────────────
ins_counts = df['Insurance Provider'].value_counts()
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(ins_counts.index, ins_counts.values, color=sns.color_palette("tab10", len(ins_counts)))
ax.set_title('Patients by Insurance Provider', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of Patients')
for i, v in enumerate(ins_counts.values):
    ax.text(i, v + 100, f'{v:,}', ha='center', fontsize=9)
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.savefig('chart7_insurance_provider.png')
plt.close()
print("Saved: chart7_insurance_provider.png")

# ── 3.8 Monthly Admissions Trend ─────────────────────────────
monthly = df.groupby(['Admission Year', 'Admission Month']).size().reset_index(name='Count')
monthly['Date'] = pd.to_datetime(monthly[['Admission Year', 'Admission Month']].rename(
    columns={'Admission Year': 'year', 'Admission Month': 'month'}).assign(day=1))
monthly = monthly.sort_values('Date')
fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(monthly['Date'], monthly['Count'], color='steelblue', linewidth=2)
ax.fill_between(monthly['Date'], monthly['Count'], alpha=0.15, color='steelblue')
ax.set_title('Monthly Admission Trend', fontsize=14, fontweight='bold')
ax.set_ylabel('Admissions')
ax.set_xlabel('Date')
plt.tight_layout()
plt.savefig('chart8_monthly_trend.png')
plt.close()
print("Saved: chart8_monthly_trend.png")

# ============================================================
# STEP 4 — SAVE CLEANED DATA
# ============================================================
df.to_csv('healthcare_cleaned.csv', index=False)
print("\n✅ Cleaned dataset saved: healthcare_cleaned.csv")

# ============================================================
# STEP 5 — KEY INSIGHTS SUMMARY
# ============================================================
print("\n" + "=" * 55)
print("KEY INSIGHTS SUMMARY")
print("=" * 55)
print(f"Total Patients Analyzed   : {len(df):,}")
print(f"Avg Billing Amount        : ${df['Billing Amount'].mean():,.2f}")
print(f"Highest Billing Condition : {avg_billing.idxmax()} (${avg_billing.max():,.2f})")
print(f"Most Common Condition     : {cond_counts.idxmax()} ({cond_counts.max():,} patients)")
print(f"Avg Length of Stay        : {df['Length of Stay'].mean():.1f} days")
print(f"Longest Stay Condition    : {avg_los.idxmax()} ({avg_los.max():.1f} days)")
print(f"Top Insurance Provider    : {ins_counts.idxmax()} ({ins_counts.max():,} patients)")
print("=" * 55)
