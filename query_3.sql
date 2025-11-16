-- Query 3: Average grade in each group for a specific subject.
SELECT AVG(g.grade) AS av_grade, gr.name
FROM grades g
JOIN students s ON g.student_id=s.id
JOIN subjects sub ON g.subject_id=sub.id
JOIN groups gr ON s.group_id = gr.id
WHERE sub.name = 'Geography'
GROUP BY gr.name
ORDER BY av_grade DESC;


