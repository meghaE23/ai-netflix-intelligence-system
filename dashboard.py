import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# KPIs
total_titles = len(df)

movies = len(
    df[df['type'] == "Movie"]
)

tv_shows = len(
    df[df['type'] == "TV Show"]
)

# Genre analysis
genres = (
    df['listed_in']
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .head(6)
)

# Create dashboard
fig = make_subplots(
    rows=1,
    cols=2,
    subplot_titles=(
        "Top Genres",
        "Movies vs TV Shows"
    )
)

# Genre chart
fig.add_trace(

    go.Bar(
        x=genres.values,
        y=genres.index,
        orientation='h'
    ),

    row=1,
    col=1
)

# Pie chart
fig.add_trace(

    go.Pie(
        labels=['Movies', 'TV Shows'],
        values=[movies, tv_shows]
    ),

    row=1,
    col=2
)

# Layout
fig.update_layout(

    title='🎬 AI Powered Netflix Dashboard',

    template='plotly_dark',

    height=600
)

# Show dashboard
fig.show()