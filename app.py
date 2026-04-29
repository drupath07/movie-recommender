import streamlit as st
from recommender import recommend
import requests
def fetch_poster(movie_name):
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey=be729b8a"
    data = requests.get(url).json()

    if data.get("Response") == "False":
        return None

    return data.get("Poster")
st.title("🎬 Movie Recommendation System")

import pandas as pd

movies = pd.read_csv("movies.csv")

movie = st.selectbox("🎬 Select a movie:", movies['title'].values)

if st.button("🚀 Recommend"):
    results = recommend(movie)

    st.subheader("🎯 Recommended Movies:")

    cols = st.columns(len(results))

    cols = st.columns(len(results))

    for i, r in enumerate(results):
        poster = fetch_poster(r)
        with cols[i]:
            if poster and poster != "N/A":
                st.image(poster)
            else:
                st.write("🎬 No Image")
            st.caption(r)

    st.info("💡 These recommendations are based on similar genres and content.")