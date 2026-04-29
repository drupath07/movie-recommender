import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Create features column
movies['features'] = movies['genres']

# Convert text into numbers
cv = CountVectorizer()
matrix = cv.fit_transform(movies['features'])

# Calculate similarity
similarity = cosine_similarity(matrix)

# Recommendation function
def recommend(movie):
    try:
        index = movies[movies['title'] == movie].index[0]
        distances = list(enumerate(similarity[index]))
        movies_list = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

        results = []
        for i in movies_list:
            results.append(movies.iloc[i[0]].title)

        return results

    except:
        return ["Movie not found"]