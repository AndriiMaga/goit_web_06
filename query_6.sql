-- Query 6: List of students in a specific group.
SELECT s.name
FROM students s
JOIN groups g ON s.group_id=g.id
WHERE g.id = 2;