import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("US_Accidents.csv", nrows=100000)  # loading 100k rows to save memory

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# -------------------------------------------------------
# Data Cleaning
# -------------------------------------------------------

df['Start_Time'] = pd.to_datetime(df['Start_Time'])
df['Hour'] = df['Start_Time'].dt.hour
df['DayOfWeek'] = df['Start_Time'].dt.day_name()
df['Month'] = df['Start_Time'].dt.month_name()

df.dropna(subset=['Severity','Weather_Condition','Start_Time'], inplace=True)

print("\nCleaned Shape:", df.shape)

# -------------------------------------------------------
# CHART 1: Accidents by Hour of Day
# -------------------------------------------------------

plt.figure(figsize=(12,5))
df['Hour'].value_counts().sort_index().plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Accidents by Hour of Day', fontsize=14, fontweight='bold')
plt.xlabel('Hour')
plt.ylabel('Number of Accidents')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('chart1_accidents_by_hour.png')
plt.show()

# -------------------------------------------------------
# CHART 2: Accidents by Day of Week
# -------------------------------------------------------

days_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
plt.figure(figsize=(10,5))
df['DayOfWeek'].value_counts().reindex(days_order).plot(kind='bar', color='coral', edgecolor='black')
plt.title('Accidents by Day of Week', fontsize=14, fontweight='bold')
plt.xlabel('Day')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=30)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('chart2_accidents_by_day.png')
plt.show()

# -------------------------------------------------------
# CHART 3: Accidents by Severity
# -------------------------------------------------------

plt.figure(figsize=(6,5))
sns.countplot(x='Severity', data=df, palette='coolwarm')
plt.title('Accident Severity Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Severity (1=Low, 4=High)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('chart3_severity.png')
plt.show()

# -------------------------------------------------------
# CHART 4: Top 10 Weather Conditions
# -------------------------------------------------------

plt.figure(figsize=(10,6))
df['Weather_Condition'].value_counts().head(10).plot(
    kind='barh', color='teal', edgecolor='black')
plt.title('Top 10 Weather Conditions During Accidents', fontsize=14, fontweight='bold')
plt.xlabel('Number of Accidents')
plt.tight_layout()
plt.savefig('chart4_weather.png')
plt.show()

# -------------------------------------------------------
# CHART 5: Accidents by Month
# -------------------------------------------------------

months_order = ['January','February','March','April','May','June',
                'July','August','September','October','November','December']
plt.figure(figsize=(12,5))
df['Month'].value_counts().reindex(months_order).plot(
    kind='bar', color='purple', edgecolor='black', alpha=0.8)
plt.title('Accidents by Month', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=30)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('chart5_accidents_by_month.png')
plt.show()

print("\n All charts saved successfully!")