import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Fill missing descriptions
df['description'] = df['description'].fillna('Unknown')

# TF-IDF Vectorization
tfidf = TfidfVectorizer(
    stop_words='english'
)

tfidf_matrix = tfidf.fit_transform(
    df['description']
)

# Cosine similarity
cosine_sim = cosine_similarity(
    tfidf_matrix
)

# Recommendation function
def recommend(title):

    try:

        idx = df[df['title'] == title].index[0]

        scores = list(
            enumerate(cosine_sim[idx])
        )

        scores = sorted(
            scores,
            key=lambda x: x[1],
            reverse=True
        )[1:6]

        indices = [
            i[0]
            for i in scores
        ]

        return df['title'].iloc[
            indices
        ].tolist()

    except:
        return ["No Recommendations"]

# Example
sample_title = df['title'].iloc[70]

print("Because you watched:", sample_title)

print(recommend(sample_title))