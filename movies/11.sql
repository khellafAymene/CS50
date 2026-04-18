select title from movies
join ratings, people , stars on people.id = stars.person_id and stars.movie_id = movies.id and movies.id = ratings.movie_id
where people.name = "Chadwick Boseman" order by ratings.rating desc limit 5
