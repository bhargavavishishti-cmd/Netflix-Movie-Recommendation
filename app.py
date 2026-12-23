

import streamlit as st
import pickle
from scipy.sparse import load_npz
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="Netflix Movie Recommendation",
    page_icon="🎬",
    layout="wide"
)

movies = pickle.load(open("movie_list.pkl", "rb"))

vectors = load_npz("vectors.npz")

st.title("🎬 Netflix Movie Recommendation System")

st.write("Discover movies similar to your favourite movie!")

movie_list = movies["original_title"].values

selected_movie = st.selectbox(
    "Select a movie:",
    movie_list
)

def recommend(movie):

    movie_index = movies[
        movies["original_title"] == movie
    ].index[0]

    distances = cosine_similarity(
        vectors[movie_index],
        vectors
    ).flatten()

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]]["original_title"]
        )

    return recommended_movies

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies For You")

    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")
