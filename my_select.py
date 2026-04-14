from sqlalchemy import create_engine, func, desc
from sqlalchemy.orm import sessionmaker

from models import Student, Grade, Subject, Teacher, Group

URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres"
engine = create_engine(URL)
Session = sessionmaker(bind=engine)
session = Session()

def select_1():
    return session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Student).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()

def select_2(subject_name):
    return session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Student).join(Subject).filter(Subject.name == subject_name) \
        .group_by(Student.id).order_by(desc('avg_grade')).limit(1).all()

def select_3(subject_name):
    return session.query(Group.name, func.round(func.avg(Grade.grade), 2).label('avg_grade')) \
        .select_from(Grade).join(Student).join(Group).join(Subject) \
        .filter(Subject.name == subject_name).group_by(Group.name).all()

def select_4():
    return session.query(func.round(func.avg(Grade.grade), 2)).select_from(Grade).scalar()

def select_5(teacher_name):
    return session.query(Subject.name).select_from(Subject).join(Teacher) \
        .filter(Teacher.fullname == teacher_name).all()

def select_6(group_name):
    return session.query(Student.fullname).select_from(Student).join(Group) \
        .filter(Group.name == group_name).all()

def select_7(group_name, subject_name):
    return session.query(Student.fullname, Grade.grade).select_from(Grade) \
        .join(Student).join(Group).join(Subject) \
        .filter(Group.name == group_name, Subject.name == subject_name).all()

def select_8(teacher_name):
    return session.query(func.round(func.avg(Grade.grade), 2)) \
        .select_from(Grade).join(Subject).join(Teacher) \
        .filter(Teacher.fullname == teacher_name).scalar()

def select_9(student_name):
    return session.query(Subject.name).select_from(Grade) \
        .join(Subject).join(Student) \
        .filter(Student.fullname == student_name).group_by(Subject.id).all()

def select_10(student_name, teacher_name):
    return session.query(Subject.name).select_from(Grade) \
        .join(Subject).join(Teacher).join(Student) \
        .filter(Student.fullname == student_name, Teacher.fullname == teacher_name) \
        .group_by(Subject.id).all()

if __name__ == "__main__":
    test_subject = session.query(Subject).first().name
    test_group = session.query(Group).first().name
    test_teacher = session.query(Teacher).first().fullname
    test_student = session.query(Student).first().fullname

    print("1. Топ 5 студентів:", select_1())
    print(f"2. Найкращий студент з '{test_subject}':", select_2(test_subject))
    print(f"3. Середній бал у групах з '{test_subject}':", select_3(test_subject))
    print("4. Загальний середній бал на потоці:", select_4())
    print(f"5. Курси, які читає {test_teacher}:", select_5(test_teacher))
    print(f"6. Студенти групи {test_group}:", select_6(test_group))
    print(f"7. Оцінки групи {test_group} з '{test_subject}':", select_7(test_group, test_subject))
    print(f"8. Середній бал, який ставить {test_teacher}:", select_8(test_teacher))
    print(f"9. Курси, які відвідує {test_student}:", select_9(test_student))
    print(f"10. Курси, які {test_teacher} читає студенту {test_student}:", select_10(test_student, test_teacher))