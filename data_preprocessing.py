import pandas as pd

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
fill_cols = [
    'country',
    'rating',
    'director',
    'cast',
    'description'
]

for col in fill_cols:
    df[col] = df[col].fillna('Unknown')

# Convert date column
df['date_added'] = pd.to_datetime(
    df['date_added'],
    errors='coerce'
)

# Extract year
df['year_added'] = df['date_added'].dt.year

print("Data preprocessing completed ✅")