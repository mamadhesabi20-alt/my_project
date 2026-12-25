import requests

def get_all_movies():
    url = "http://127.0.0.1:8000/getall"
    response = requests.get(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return f"output: {response}"


def add_new_movie(name, year, country, imdb_rate, posters):
    url = "http://127.0.0.1:8000/add-movie"
    my_params = {
        "name" : name ,
        "year" : year ,
        "country" : country ,
        "imdb_rate" : imdb_rate ,
        "posters" : posters
    }
    response = requests.post(url, params=my_params)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response


def update_a_movie(name, year, country, imdb_rate, posters):
    url = "http://127.0.0.1:8000/update-movie"
    my_params = {
        "name" : name ,
        "year" : year ,
        "country" : country ,
        "imdb_rate" : imdb_rate ,
        "posters" : posters
    }
    response = requests.put(url, params=my_params)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response


def delete_movie_by_name(name):
    url = f"http://127.0.0.1:8000/delete_by_name/{name}"
    response = response.delete(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response

#if __name__ == "__main__":
    print(get_all_movies())


def get_movie_information(name):
    url = f"http://127.0.0.1:8000/movie-information/{name}"
    response = requests.get(url)
    
    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response