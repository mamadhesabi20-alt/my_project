import streamlit as st
import app_api


st.title('API STREAMLIT PROJECT')

option = st.sidebar.selectbox('Select Your option: ', 
('CALL MOVIE API BY ID', 'CALL MOVIE API BY NAME', 
 'MOVIE LIST BY PAGE'))

if option == 'CALL MOVIE API BY ID':
    movie_id = st.number_input('Enter movie id: ', min_value=1, max_value= 250)
    if st.button('Show info'):
        result = app_api.get_movie_info_by_id(movie_id)
        if result != 'ERROR':
            st.write(result)
        else:
            st.error('Info Not Found')

elif option == 'CALL MOVIE API BY NAME':
    movie_name = st.text_input('Enter Movie name: ', max_chars=50)
    page = st.number_input('enter page id: ', min_value=1)

    if st.button('Show Info'):
        result = app_api.get_movie_info_by_name(movie_name, page)

        if result != 'ERROR':
            st.write(result)
        else:
            st.error('Info Not Found')

elif option == 'MOVIE LIST BY PAGE':
    page = st.number_input('enter movie page list', min_value=1)
    if st.button('Show Movie List'):
        result = app_api.get_movie_list(page)
        if result != 'ERROR':
            st.write(result)
        else:
            st.error('Data Not Found')