import os
import pickle
import streamlit as st

# Correct paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "..", "models")

movie_path = os.path.join(MODEL_DIR, "movie_list.pkl")
similarity_path = os.path.join(MODEL_DIR, "similarity.pkl")

# Load files
movies = pickle.load(open(movie_path, "rb"))
similarity = pickle.load(open(similarity_path, "rb"))

# Recommendation function
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movies_list:
        recommendations.append(movies.iloc[i[0]].title)

    return recommendations

# Streamlit UI
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Recommendation System")

st.write(
    "Select a movie and get the top 5 similar movie recommendations."
)

selected_movie = st.selectbox(
    "Choose a movie",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(f"🎥 {movie}")