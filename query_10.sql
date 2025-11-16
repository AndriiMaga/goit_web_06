-- Query 10: List of courses taught by a specific teacher that are attended by a specific student.
SELECT DISTINCT sub.name
FROM grades g
JOIN students s ON g.student_id = s.id
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE s.id = 2
  AND t.id = 4;
