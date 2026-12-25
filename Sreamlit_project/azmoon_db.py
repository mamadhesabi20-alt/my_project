import streamlit as st
import sqlite3

DB_NAME3 = 'Etl3.db'

def init_db():
    conn = sqlite3.connect(DB_NAME3)
    conn.close

def create_table():
    query = '''
        CREATE TABLE IF NOT EXISTS foroosh
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        quantity INTIGER
        )
    '''
    conn = sqlite3.connect(DB_NAME3)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

#create_table()
############################################

def delete_record_by_id(id):
    query = 'DELETE FROM foroosh WHERE id = ?'
    conn = sqlite3.connect(DB_NAME3)
    cursor = conn.cursor()
    cursor = conn.execute(query, (id,))
    conn.commit()
    conn.close()

def insert_record(name, quantity):
    query = '''
    INSERT INTO foroosh(name, quantity)
    VALUES(?, ?)
    '''
    conn = sqlite3.connect(DB_NAME3)
    cursor = conn.cursor()
    cursor.execute(query, (name, quantity))
    conn.commit()
    conn.close()

st.title('FOOD ORDERING SYSTEM')


option = st.sidebar.selectbox('SABT SEFARESH',('FAST FOOD', 'DRINK', 'SALAD', 'DESSERT', 'cancel order') )

if option == 'FAST FOOD':
    st.image('./image/food.jpg')
    fast = st.selectbox('SELECT YOUR FAST FOOD', ('pizza', 'hamburger', 'sausage'))
    tedad = st.slider('Select your number:')
    if st.button('OK'):
        insert_record(fast, tedad)
        st.success('Your order has been registered')

elif option == 'DRINK':
    st.image('./image/drink.jpg')
    drink = st.selectbox('SELECT YOUR DRINK', ('pepsi', 'delster'))
    tedad = st.slider('Select your number: ')
    if st.button('OK'):
        insert_record(drink, tedad)
        st.success('Your order has been registered')

elif option == 'DESSERT':
    st.image('./image/desserts.jpg')
    dessert = st.selectbox('SELECT YOUR DESSERT', ('ICR CAREAM', 'CAKE', 'PIE'))
    tedad = st.slider('Select your number: ')
    if st.button('OK'):
        insert_record(dessert, tedad)
        st.success('Your order has been registered')

elif option == 'SALAD':
    st.image('./image/salad.jpg')
    salad = st.selectbox('SELECT YOUR SALAD', ('GREEK SALAD', 'CAESAR SALAD', 'PASTA SALAD'))
    tedad = st.slider('Select your number: ')
    if st.button('OK'):
        insert_record(salad, tedad)
        st.success('Your order has been registered')

elif option == 'cancel order':
    ID = st.number_input('Enter the order ID: ') 
    if st.button('Cancel Order'):
        delete_record_by_id(ID)
        st.success('Your order has been cancelled')