
import streamlit as st
import pickle
import requests
from scipy.sparse import load_npz
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="Netflix Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

with open("movie_list.pkl", "rb") as file:
    movies = pickle.load(file)

movie_vectors = load_npz("vectors.npz")
similarity = cosine_similarity(movie_vectors, movie_vectors)

TMDB_TOKEN = st.secrets["TMDB_TOKEN"]

@st.cache_data(show_spinner=False)
def get_movie_details(movie_name):
    url = "https://api.themoviedb.org/3/search/movie"

    headers = {
        "Authorization": f"Bearer {TMDB_TOKEN}",
        "accept": "application/json"
    }

    params = {
        "query": movie_name,
        "include_adult": False
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        results = response.json().get("results", [])

        if results:
            result = results[0]
            poster_path = result.get("poster_path")

            if poster_path:
                return (
                    "https://image.tmdb.org/t/p/w500"
                    + poster_path
                )

    except requests.RequestException:
        return None

    return None


def recommend(movie):
    movie_index = movies[
        movies["original_title"] == movie
    ].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []

    for index, score in movie_list:
        if index == movie_index:
            continue

        recommended_movies.append(
            movies.iloc[index]["original_title"]
        )

        if len(recommended_movies) == 5:
            break

    return recommended_movies


st.title("🎬 Netflix Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movies!"
)

selected_movie = st.selectbox(
    "Select a movie",
    movies["original_title"].values
)

if st.button("Recommend Movies"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    columns = st.columns(5)

    for column, movie_name in zip(
        columns, recommendations
    ):
        with column:
            poster = get_movie_details(movie_name)

            if poster:
                st.image(
                    poster,
                    use_container_width=True
                )
            else:
                st.info("Poster unavailable")

            st.caption(movie_name)
