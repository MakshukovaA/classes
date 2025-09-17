class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, some_lecturer, course, grade):
        if not isinstance(some_lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress or course not in some_lecturer.courses_attached:
            return 'Ошибка'
        if not (1 <= grade <= 10):
            return 'Ошибка'

        if course in some_lecturer.grades:
            some_lecturer.grades[course].append(grade)
        else:
            some_lecturer.grades[course] = [grade]
        return None

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def rate_hw(self, some_student, course, grade):
        if not isinstance(some_student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in some_student.courses_in_progress:
            return 'Ошибка'
        if not (1 <= grade <= 10):
            return 'Ошибка'

        if course in some_student.grades:
            some_student.grades[course].append(grade)
        else:
            some_student.grades[course] = [grade]
        return None

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))
print(student.rate_lecture(lecturer, 'Java', 8))
print(student.rate_lecture(lecturer, 'С++', 8))
print(student.rate_lecture(reviewer, 'Python', 6))
print(lecturer.grades)