
import streamlit as st
import pickle
import gzip

# Load saved files
movies = pickle.load(open("movie_list.pkl", "rb"))

with gzip.open("similarity.pkl.gz", "rb") as file:
    similarity = pickle.load(file)

# Website settings
st.set_page_config(
    page_title="Netflix Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Website heading
st.title("🎬 Netflix Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movie!"
)

# Movie dropdown
movie_list = movies["title"].values

selected_movie = st.selectbox(
    "Select a movie:",
    movie_list
)

# Recommendation function
def recommend(movie):

    movie_index = movies[
        movies["title"] == movie
    ].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies


# Recommendation button
if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies For You")

    for i, movie in enumerate(recommendations, 1):

        st.write(f"{i}. 🎥 {movie}")
