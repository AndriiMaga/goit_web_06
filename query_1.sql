--Query 1: Top 5 students with the highest average grade across all subjects.
SELECT s.id, s.name, AVG(g.grade) AS av_grade
FROM students s
JOIN grades AS g ON g.student_id=s.id
GROUP BY s.id, s.name
ORDER BY av_grade DESC
LIMIT 5;

