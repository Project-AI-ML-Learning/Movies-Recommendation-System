import streamlit as st
import pickle
import pandas as pd
import joblib   

st.title("Movie Recommendation System")

with open('movies.pkl', 'rb') as f:        # rb = read ✅
    movies = pd.DataFrame(pickle.load(f))  # load dict → DataFrame

similarity_matrix = joblib.load('similarity.joblib') # ✅

movie_list = movies['title'].values

def similarity(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    recommendations = similarity_matrix[movie_index]  # ✅
    movies_list = sorted(enumerate(recommendations), reverse=True, key=lambda x:x[1])[1:6]
    recommendations_movies = []
    
    for i in movies_list:
        recommendations_movies.append(movies.iloc[i[0]].title)
    return recommendations_movies

movie_name = st.selectbox("Select a movie", movie_list)

if st.button("Recommend"):
    r = similarity(movie_name)  # Replace "Selected Movie" with the actual selected movie from the selectbox

    st.write("Recommendations will be displayed here.")
    for i in r:
        st.write(i)

