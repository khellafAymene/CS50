SELECT m.title
FROM movies m
JOIN stars s1 ,people p1 ON m.id = s1.movie_id and s1.person_id = p1.id

JOIN stars s2 ON m.id = s2.movie_id
JOIN people p2 ON s2.person_id = p2.id
WHERE p1.name = 'Bradley Cooper'
  AND p2.name = 'Jennifer Lawrence';
