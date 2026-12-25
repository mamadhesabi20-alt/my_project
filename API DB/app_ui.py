import streamlit as st
import app_api
import app

st.title('API STREAMLIT PROJECT')

option = st.sidebar.selectbox('Select Your option: ', 
('ADD MOVIE API BY ID', 'ADD MOVIE API BY NAME', 
 'MOVIE LIST BY PAGE', 'DELETE MOVIE BY ID', 'DELETE MOVIE BY NAME'))

if option == 'ADD MOVIE API BY ID':
    movie_id = st.number_input('Enter movie id: ', min_value=1, max_value= 250)
    if st.button('Add&Show info'):
        result = app_api.get_movie_info_by_id(movie_id)
        if result != 'ERROR':
            app.insert_record(result[0], result[2], result[1], result[4])
            st.write(result)
        else:
            st.error('Info Not Found')

elif option == 'ADD MOVIE API BY NAME':
    movie_name = st.text_input('Enter Movie name: ', max_chars=50)
    page = st.number_input('enter page id: ', min_value=1)

    if st.button('Add&Show Info'):
        result = app_api.get_movie_info_by_name(movie_name, page)

        if result != 'ERROR':
            app.insert_record(result[0], result[2], result[1], result[3])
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

elif option == 'DELETE MOVIE BY ID':
    movie_id = st.number_input('Enter movie id: ', min_value=1, max_value= 250)
    if st.button('Delete info'):
        app.delete_record_by_id(movie_id)
        st.success('The Movie has been removed')

elif option == 'DELETE MOVIE BY NAME':
    movie_name = st.text_input('Enter Movie name: ', max_chars=50)

    if st.button('Delete Info'):
        result = app_api.get_movie_info_by_name(movie_name)
        if result != 'ERROR':
            app.delete_record_by_name(movie_name)
            st.write(result)
            st.success('The Movie has been removed')