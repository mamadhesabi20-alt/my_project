import app_api
import app_db
ls = []
for i in range(10):
    result = app_api.get_movie_list(i)
    ls.append(result)

data = []

for page in ls:
    for movie in page:
        data.append((
            movie['title'],
            movie['year'],
            movie['country'],
            movie['rate'],
            movie['poster']
        ))

app_db.insert_record_2(data)