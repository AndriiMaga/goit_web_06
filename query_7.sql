-- Query 7: Grades of students in a specific group for a specific subject.
SELECT s.name, g.name, sub.name, gr.grade
FROM grades gr
JOIN students s ON gr.student_id = s.id
JOIN groups g ON s.group_id = g.id
JOIN subjects sub ON gr.subject_id = sub.id
WHERE g.id = 1
    AND sub.name = 'Geography';
