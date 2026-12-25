import streamlit as st
import app_db

st.title('STREAMLIT DATABASE')
option = st.sidebar.selectbox('Choose your option', ('INSERT RECORD', 'DELETE RECORD BY ID','SELECT ALL'
, 'SELECT RECORD BY ID','UPDATE RECORD BY ID'))

if option == 'INSERT RECORD':
    name = st.text_input('Enter name of product: ')
    price = st.number_input('Enter price of product: ')
    quantity = st.slider('select quantity of product: ')

    if st.button('INSERT'):
        app_db.insert_record(name, price, quantity)
        st.success('Record Inserted to DB successfully')

elif option == 'SELECT ALL':
    if st.button('SHOW ALL RECORDS'):
        result = app_db.select_all_records()
        st.write(result)

elif option == 'SELECT RECORD BY ID':
    ID = st.number_input('Enter the desired ID: ')
    if st.button('SELECT'):
        result = app_db.select_records_by_id(ID)
        st.write(result)

elif option == 'DELETE RECORD BY ID':
    ID = st.number_input('Enter the desired ID: ')
    if st.button('DELETE'):
        app_db.delete_record_by_id(ID)
        st.success('Delete Secord')

elif option == 'UPDATE RECORD BY ID':
    ID = st.number_input('Enter the desired ID: ')
    price = st.number_input('Enter the new price: ')
    if st.button('UPDATE'):
        app_db.update_record_by_id(ID, price)    
