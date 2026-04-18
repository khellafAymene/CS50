select distinct(name) from people
join directors,movies,ratings on directors.movie_id = movies.id and directors.person_id = people.id and ratings.movie_id = movies.id
where ratings.rating >= 9.0
