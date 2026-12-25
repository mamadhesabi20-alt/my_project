import sqlite3

DB_NAME = 'Products.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()


def create_table():
    query = '''
        CREATE TABLE IF NOT EXISTS mobile
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        quantity INTIGER
        )
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

####################################
#create_table()

def insert_record(name, price, quantity):
    query = '''
    INSERT INTO mobile(name, price, quantity)
    VALUES(?, ?, ?)
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (name, price, quantity))
    conn.commit()
    conn.close()
######################################

#insert_record('SONY', 2000.0, 50)
#insert_record('S25', 2500.0, 40)

def select_all_records():
    query = 'SELECT * FROM mobile'
    #query = 'SELECT name, price FROM mobile'

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query).fetchall()
    conn.close()
    return rows
    #row = satr
#####################################
#print(select_all_records())
def select_records_by_id(id):
    query = 'SELECT * FROM mobile WHERE id = ?'
    #query = 'SELECT name , price FROM mobile'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query, (id,)).fetchone()
    conn.close()
    return rows
#################################
def select_records_by_name(name):
    query = 'SELECT * FROM mobile WHERE name = ?'
    #query = 'SELECT name , price FROM mobile'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query, (name,)).fetchone()
    conn.close()
    return rows
###################################
#print(select_records_by_name('iphone'))
def delete_record_by_id(id):
    query = 'DELETE FROM mobile WHERE id = ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor = conn.execute(query, (id,))
    conn.commit()
    conn.close()
##################################
#delete_record_by_id(1)
def delete_record_by_name(name):
    query = 'DELETE FROM mobile WHERE name = ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor = conn.execute(query, (name,))
    conn.commit()
    conn.close()
##################################
#delete_record_by_name('S25')
def update_record_by_id(id, price):
    query = '''
    UPDATE mobile
    SET price = ?
    WHERE id = ?
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (price, id))
    conn.commit()
    conn.close()
##################################
update_record_by_id(5, 27000)