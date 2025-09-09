import pandas as pd

# Load dataset
df = pd.read_csv('StudentsPerformance.csv')

# Subjects to analyze
subjects = ['math score', 'reading score', 'writing score']

for subject in subjects:
    print(f"\n📊 Statistics for {subject.title()}:")
    print(f"Mean: {round(df[subject].mean(), 2)}")
    print(f"Median: {df[subject].median()}")
    print(f"Mode: {df[subject].mode()[0]}")
    print(f"Variance: {round(df[subject].var(), 2)}")
    print(f"Standard Deviation: {round(df[subject].std(), 2)}")
