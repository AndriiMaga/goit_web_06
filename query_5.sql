-- Query 5: List of courses taught by a specific teacher.
SELECT sub.name
FROM subjects sub
JOIN teachers t ON sub.teacher_id = t.id
WHERE t.id = 2;
