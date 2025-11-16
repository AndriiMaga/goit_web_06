-- Query 9: List of courses attended by a specific student.
SELECT DISTINCT sub.name
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN students s ON g.student_id = s.id
WHERE s.id = 5;