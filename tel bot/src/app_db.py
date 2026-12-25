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
        country TEXT,
        year INTEGER,
        imdb_rate REAL,
        posters TEXT
        )  
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

create_table()


def insert_record(name, country, year, imdb_rate, posters):
    query = '''
    INSERT INTO movies(name, country, year, imdb_rate, posters)
    VALUES(?, ?, ?, ?, ?)
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (name, country, year, imdb_rate, posters))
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


def insert_record_2(data):
    query = '''
    INSERT INTO movies(name, country, year, imdb_rate, posters)
    VALUES(?, ?, ?, ?, ?)
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.executemany(query, data)
    conn.commit()
    conn.close()


def update_movies_by_name(name, year, country, imdb_rate, posters):
    query = '''
    UPDATE movies
    SET year = ?, country = ?, imdb_rate = ?, posters = ?
    WHERE name = ?
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (year, country, imdb_rate, posters, name))
    conn.commit()
    conn.close()
##########################################################
#update_movies_by_name("Pulp Fiction",1999, "Korea", 0.7)


def movie_by_name_from_db(name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = """
    SELECT name, year, country, imdb_rate, posters 
    FROM movies 
    WHERE name = ? 
    LIMIT 1
    """
    row = cursor.execute(query, (name,)).fetchone()
    conn.close()

    if row:
        return {
            "name": row[0],
            "year": row[1],
            "country": row[2],
            "imdb_rate": row[3],
            "posters": row[4]
        }
    return []
##########################################################
#print(movie_by_name_from_db("Fight Club"))

