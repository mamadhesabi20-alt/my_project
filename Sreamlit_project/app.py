import streamlit as st
import pandas as pd
import numpy as np

st.title('PYTHON FOR KIDS')

st.image('./image/im.jpg')

jeld = st.radio('Select the volume you want',('1','2','3','4'))

zaban = st.selectbox('Select Book Language',('English', 'Persian'))


tedad = st.slider('select the number of Books', min_value=1, max_value=10)

city = st.selectbox('Select Your City',('Tehran', 'Ahvaz', 'Isfahan', 'Shiraz'), index=1)


name = st.text_input('Enter Your Name', max_chars=20)

phone = st.text_input('Enter Your Phone Number', max_chars=11)

Description = st.text_area('Enter Your address', max_chars=100)

st.write(f'{tedad} copies')
st.write(f'Your City is : {city}')
st.write(f'volume : {jeld}')
st.write(f'Language : {zaban}')

if st.button('Place Order'):
    st.success('This Action Done Sucessfully')

