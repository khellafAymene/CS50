select distinct(name) from people
join movies,stars on stars.movie_id = movies.id and stars.person_id = people.id
where movies.year = 2004 order by people.birth
