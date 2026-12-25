import sqlite3

DB_NAME = 'MoviesData.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()

init_db()

def create_table():
    query = '''
        CREATE TABLE IF NOT EXISTS movies
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT,
        imdb_rate REAL,
        year INTEGER,
        country TEXT,
        images TEXT
        )  
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

create_table()


def insert_record(name, country, year, imdb_rate, images):
    query = '''
    INSERT INTO movies(name, country, year, imdb_rate, images)
    VALUES(?, ?, ?, ?, ?)
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (name, country, year, imdb_rate, images))
    conn.commit()
    conn.close()
######################################

#insert_record('

def select_all_records():
    query = 'SELECT * FROM movies'
    #query = 'SELECT name, country FROM movies'

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query).fetchall()
    conn.close()
    return rows
    #row = satr
#####################################
#print(select_all_records())
def select_records_by_id(id):
    query = 'SELECT * FROM movies WHERE id = ?'
    #query = 'SELECT name , country FROM movies'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query, (id,)).fetchone()
    conn.close()
    return rows
#################################
def select_records_by_name(name):
    query = 'SELECT * FROM movies WHERE name = ?'
    #query = 'SELECT name , country FROM movies'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query, (name,)).fetchone()
    conn.close()
    return rows
###################################
#print(select_records_by_name('iphone'))
def delete_record_by_id(id):
    query = 'DELETE FROM movies WHERE id = ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor = conn.execute(query, (id,))
    conn.commit()
    conn.close()
##################################
#delete_record_by_id(1)
def delete_record_by_name(name):
    query = 'DELETE FROM movies WHERE name = ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor = conn.execute(query, (name,))
    conn.commit()
    conn.close()
##################################
#delete_record_by_name('S25')
def update_record_by_id(id, country):
    query = '''
    UPDATE movies
    SET country = ?
    WHERE id = ?
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (country, id))
    conn.commit()
    conn.close()
##################################
#update_record_by_id(5, 27000)

