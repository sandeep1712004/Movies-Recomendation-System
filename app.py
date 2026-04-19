import streamlit as st
import nltk
import sklearn 
import pandas as pd
import pickle 
import joblib

st.title("Movie Recomendation System")
with open('movies.pickle','rb') as m:
    movies = pickle.load(m)

similarity=joblib.load('similarity.joblib')


movie_titles=movies['title'].values
def recommend(name_movie):
    movie_index=movies[movies['title']==name_movie].index[0]
    recommendations=similarity[movie_index]
    movie_list=sorted(enumerate(recommendations), reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies    



name_movie = st.selectbox(
    'Select a movie',
    movie_titles)    

if st.button('Recommend'):
    recommendations=recommend(name_movie)
    st.write('The recommended movies are :')
    for i in recommendations:
        st.write(i)

    