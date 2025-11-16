from connect_db import make_connection, database
from faker import Faker
from datetime import datetime
import random



NUMBER_STUDENTS = 30
NUMBER_GROUPS = 3
NUMBER_TEACHER = 5
NUMBER_SUBJECTS = 7

fake = Faker()

def seed():

    teacher_ids = []
    with make_connection(database) as conn:
        cursor = conn.cursor()

        # groups
        groups = ["GR-1", "GR-2", "GR-3"]
        for g in groups:
            cursor.execute("INSERT INTO groups (name) VALUES (?)", (g,))

        # teachers
        for t in range(NUMBER_TEACHER):
            fake_name = fake.name()
            cursor.execute("INSERT INTO teachers (name) VALUES (?)", (fake_name,))
            teacher_id = cursor.lastrowid
            teacher_ids.append(teacher_id)

        # subjects
        subjects = ["Math", "Physics", "Chemistry", "Biology", "Geography", "History", "Economics"]
        for s in range(NUMBER_SUBJECTS):
            fake_subject = random.choice(subjects)
            chosen_teacher = random.choice(teacher_ids)
            cursor.execute("INSERT INTO subjects (name, teacher_id) VALUES (?, ?)", (fake_subject, chosen_teacher) )

        # students
        student_ids = []
        for _ in range(NUMBER_STUDENTS):
            student_name = fake.name()
            group_id = random.randint(1, NUMBER_GROUPS)
            cursor.execute(
                "INSERT INTO students (name, group_id) VALUES (?, ?)",
                (student_name, group_id),
            )
            student_ids.append(cursor.lastrowid)

        cursor.execute("SELECT id FROM subjects")
        subject_rows = cursor.fetchall()
        subject_ids = [row[0] for row in subject_rows]

        # grades
        for student_id in student_ids:
            num_grades = random.randint(10, 20)
            for _ in range(num_grades):
                subject_id = random.choice(subject_ids)
                grade = random.randint(60, 100)
                date_received = fake.date_between(start_date="-6M", end_date="today")
                cursor.execute(
                    """
                    INSERT INTO grades (student_id, subject_id, grade, date_received)
                    VALUES (?, ?, ?, ?)
                    """,
                    (student_id, subject_id, grade, str(date_received)),
                )

if __name__ == "__main__":
    seed()