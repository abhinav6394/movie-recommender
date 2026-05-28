import streamlit as st
import pickle
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #FF4B4B;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: #BBBBBB;
    margin-bottom: 40px;
}

.movie-card {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    height: 180px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    transition: 0.3s;
}

.movie-card:hover {
    transform: scale(1.05);
}

.movie-title {
    font-size: 18px;
    font-weight: bold;
    color: white;
    margin-top: 10px;
}

.footer {
    text-align: center;
    margin-top: 50px;
    color: gray;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ---------------- #

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---------------- RECOMMEND FUNCTION ---------------- #

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies

# ---------------- HEADER ---------------- #

st.markdown('<div class="title">🎬 Movie Recommender System</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Discover movies similar to your favorites </div>',
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("About")

st.sidebar.info("""
This Movie Recommendation System uses:

- Content-Based Filtering
- Cosine Similarity
- Machine Learning

Built with:
- Python
- Streamlit
- Pandas
- Scikit-learn
""")

st.sidebar.markdown("---")

st.sidebar.success("Select a movie and get recommendations instantly!")

# ---------------- MOVIE SELECT ---------------- #

selected_movie = st.selectbox(
    "🎥 Select a Movie",
    movies['title'].values
)

# ---------------- BUTTON ---------------- #

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.markdown("## Recommended Movies")

    cols = st.columns(5)

    for idx, col in enumerate(cols):

        with col:

            st.markdown(f"""
            <div class="movie-card">
                <div style="font-size:60px;">🎞️</div>
                <div class="movie-title">
                    {recommendations[idx]}
                </div>
            </div>
            """, unsafe_allow_html=True)




# previously deleted code
# import streamlit as st
# import pickle
# import pandas as pd



# movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
# movies = pd.DataFrame(movies_dict)

# similarity = pickle.load(open('similarity.pkl', 'rb'))

# # Recommendation function
# def recommend(movie):

#     movie_index = movies[movies['title'] == movie].index[0]
    
#     distances = similarity[movie_index]

#     movie_list = sorted(
#         list(enumerate(distances)),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]

#     recommended_movies = []
#     # recommended_movies_posters = []

#     for i in movie_list:
        
        
#         recommended_movies.append(
#             movies.iloc[i[0]].title
#         )
      

#     return recommended_movies 


# # Website title
# st.title("Movie Recommender System")

# selected_movie = st.selectbox(
#     "Select a movie",
#     movies['title'].values
# )

# if st.button("Recommend"):

#     name = recommend(selected_movie)
    
#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1:
#         st.text(name[0])
#     with col2:
#         st.text(name[1])
#     with col3:
#         st.text(name[2])
#     with col4:
#         st.text(name[3])
#     with col5:
#         st.text(name[4])           
    