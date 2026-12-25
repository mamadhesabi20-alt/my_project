from fastapi_offline import FastAPIOffline
import app_db
app = FastAPIOffline()


@app.get('/home')
def get_index():
    return {'Welcome': 'To My WebSite Based AI REVELUTION '}

@app.get('/getall')
def show_all_movies():
    return app_db.select_all_records()

@app.get('/get_movie_by_name/{name}')
def get_movie_by_name(name):
    return app_db.select_records_by_name(name)

@app.delete('/delete_by_name/{name}')
def remove_movie_by_name(name):
    app_db.delete_record_by_name(name)
    return "The movie was deleted"

@app.delete('/delete_by_name/{id}')
def remove_movie_by_id(id):
    app_db.delete_record_by_id(id)
    return "The movie was deleted"

@app.post("/add-movie")
def add_new_movie(name, year:int, country, imdb_rate:float , posters):
    app_db.insert_record(name, year, country, imdb_rate, posters)
    return f"{name} added to movie list."

@app.put("/update-movie")
def update_a_movie(name, year:int, country, imdb_rate:float, posters):
    app_db.update_movies_by_name(name, year, country, imdb_rate, posters)
    return f"{name} updated."

@app.get("/movie-information/{name}")
def movie_data_by_name(name):
    return app_db.movie_by_name_from_db(name)