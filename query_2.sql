-- Query 2: Student with the highest average grade in a specific subject.
SELECT s.id, s.name, AVG(g.grade) AS av_grade
FROM students s
JOIN grades AS g ON g.student_id=s.id
JOIN subjects sub ON g.subject_id=sub.id
WHERE sub.name = "Geography"
GROUP BY s.id, s.name
ORDER BY av_grade DESC
LIMIT 1;

