import pandas as pd

# Source 1: CSV
df = pd.read_csv('data.csv')

# Source 2: Extra data (second source)
extra_data = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Bonus': [5, 3, 4, 2]
})

# Combine data
combined = pd.merge(df, extra_data, on='Name')

# Create new column
combined['Final Score'] = combined['Score'] + combined['Bonus']

# Print results
print("Combined Data:")
print(combined)

print("\nSummary:")
print(combined.describe())