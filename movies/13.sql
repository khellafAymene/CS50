SELECT distinct(p.name)
FROM people p
JOIN people p1 ,movies m ON p1.id = s.person_id
JOIN stars s ON m.id = s.movie_id
JOIN stars s1  ON s1.movie_id = m.id and s1.person_id = p.id and p.name != 'Kevin Bacon'
WHERE p1.name = 'Kevin Bacon'
  AND p1.birth = 1958


