import random
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Group, Student, Teacher, Subject, Grade

URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres"
engine = create_engine(URL)

Session = sessionmaker(bind=engine)
session = Session()

fake = Faker('uk_UA')

def seed_data():
    session.query(Grade).delete()
    session.query(Student).delete()
    session.query(Subject).delete()
    session.query(Teacher).delete()
    session.query(Group).delete()
    session.commit()

    print("Починаємо заповнення бази даних...")

    groups = [Group(name=f"Група {fake.word().capitalize()}-{i}") for i in range(1, 4)]
    session.add_all(groups)
    session.commit()

    teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    session.commit()

    subject_names = [
        "Вища математика", "Програмування на Python", "Бази даних", 
        "Історія України", "Англійська мова", "Філософія", 
        "Алгоритми", "Веб-дизайн"
    ]
    subjects = [Subject(name=name, teacher_id=random.choice(teachers).id) for name in subject_names]
    session.add_all(subjects)
    session.commit()

    students = [Student(fullname=fake.name(), group_id=random.choice(groups).id) for _ in range(40)]
    session.add_all(students)
    session.commit()

    for student in students:
        for _ in range(random.randint(10, 20)):
            grade = Grade(
                grade=random.randint(1, 12),
                grade_date=fake.date_between(start_date='-1y', end_date='today'),
                student_id=student.id,
                subject_id=random.choice(subjects).id
            )
            session.add(grade)
    session.commit()

    print("Базу даних успішно заповнено!")

if __name__ == "__main__":
    seed_data()