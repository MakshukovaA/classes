class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            print("Ошибка: Невозможно поставить оценку лектору")

    def average_grade(self):
        total = 0
        count = 0
        for grades_list in self.grades.values():
            total += sum(grades_list)
            count += len(grades_list)
        return total / count if count else 0

    def __str__(self):
        res = f"Студент: {self.name} {self.surname}\n"
        res += f"Средняя оценка за домашние задания: {self.average_grade():.2f}\n"
        res += f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
        res += f"Завершённые курсы: {', '.join(self.finished_courses)}"
        return res

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        total = 0
        count = 0
        for grades_list in self.grades.values():
            total += sum(grades_list)
            count += len(grades_list)
        return total / count if count else 0

    def __str__(self):
        res = f"Лектор: {self.name} {self.surname}\n"
        res += f"Средняя оценка за лекции: {self.average_grade():.2f}"
        return res

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            print("Ошибка: Невозможно поставить оценку студенту")

    def __str__(self):
        return f"Проверяющий: {self.name} {self.surname}"


def average_student_grade_for_course(students, course_name):
    total = 0
    count = 0
    for student in students:
        if course_name in student.grades:
            total += sum(student.grades[course_name])
            count += len(student.grades[course_name])
    return total / count if count > 0 else 0


def average_lecturer_grade_for_course(lecturers, course_name):
    total = 0
    count = 0
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total += sum(lecturer.grades[course_name])
            count += len(lecturer.grades[course_name])
    return total / count if count > 0 else 0


lecturer1 = Lecturer('Ivan', 'Petrov')
lecturer1.courses_attached = ['Python', 'Git']

lecturer2 = Lecturer('Anna', 'Sidorova')
lecturer2.courses_attached = ['Python', 'Java']

reviewer1 = Reviewer('Maksim', 'Ivanov')
reviewer1.courses_attached = ['Python', 'Git']

reviewer2 = Reviewer('Olga', 'Volkova')
reviewer2.courses_attached = ['Python', 'Java']

student1 = Student('Sergey', 'Kuznetsov', 'male')
student1.courses_in_progress = ['Python', 'Git']
student1.finished_courses = ['Введение в программирование']

student2 = Student('Elena', 'Popova', 'female')
student2.courses_in_progress = ['Python', 'Java']
student2.finished_courses = ['Основы алгоритмов']

reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Git', 10)
reviewer2.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student2, 'Java', 7)

student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Git', 9)
student2.rate_lecture(lecturer1, 'Python', 8)

student1.rate_lecture(lecturer2, 'Python', 7)
student2.rate_lecture(lecturer2, 'Python', 7)
student2.rate_lecture(lecturer2, 'Java', 10)

print(reviewer1)
print(lecturer1)
print(student1)
print(reviewer2)
print(lecturer2)
print(student2)

print(f"lecturer1 > lecturer2? {lecturer1 > lecturer2}")
print(f"student1 < student2? {student1 < student2}")


students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

python_students_avg = average_student_grade_for_course(students_list, 'Python')
git_students_avg = average_student_grade_for_course(students_list, 'Git')
java_students_avg = average_student_grade_for_course(students_list, 'Java')

python_lecturers_avg = average_lecturer_grade_for_course(lecturers_list, 'Python')
git_lecturers_avg = average_lecturer_grade_for_course(lecturers_list, 'Git')
java_lecturers_avg = average_lecturer_grade_for_course(lecturers_list, 'Java')

print(f"Средняя оценка студентов за домашние задания на курсе Python: {python_students_avg:.2f}")
print(f"Средняя оценка студентов за домашние задания на курсе Git: {git_students_avg:.2f}")
print(f"Средняя оценка студентов за домашние задания на курсе Java: {java_students_avg:.2f}")

print(f"Средняя оценка лекторов за лекции на курсе Python: {python_lecturers_avg:.2f}")
print(f"Средняя оценка лекторов за лекции на курсе Git: {git_lecturers_avg:.2f}")
print(f"Средняя оценка лекторов за лекции на курсе Java: {java_lecturers_avg:.2f}")