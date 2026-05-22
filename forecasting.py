import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Year trend
year_trend = (
    df['release_year']
    .value_counts()
    .sort_index()
)

trend_df = year_trend.reset_index()

trend_df.columns = [
    'Year',
    'Titles'
]

# Features & target
X = trend_df[['Year']]
y = trend_df['Titles']

# Train model
model = LinearRegression()

model.fit(X, y)

# Future prediction
future_years = np.array([
    2022,
    2023,
    2024,
    2025,
    2026,
    2027
]).reshape(-1,1)

future_predictions = model.predict(
    future_years
)

# Confidence score
confidence = round(
    model.score(X, y) * 100,
    2
)

print("Forecasting completed ✅")
print("AI Confidence:", confidence)