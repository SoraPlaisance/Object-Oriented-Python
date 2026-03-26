import re

# 1: Class Definition

class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades
        
    def add_grade(self, grade):
        self.grades.append(grade)
        
    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        
    def grades_tuple(self):
        return tuple(self.grades)

# 2: Working with Objects
        
student1 = Student("Sayori", "sayori@gmail.com", [67, 73])
student2 = Student("Yuri", "yuri@gmail.com", [98, 100])
student3 = Student("Natsuki", "natsuki@gmail.com", [86, 90])

student1.add_grade(80)
student1.add_grade(65)

student2.add_grade(97)
student2.add_grade(95)

student3.add_grade(77)
student3.add_grade(88)

for student in [student1, student2, student3]:
    student.display_info()
    print(f"Average Grade: {student.average_grade():.2f}")
    print("-" * 30)

# 3: Dictionary & Set Integration
    
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

def get_student_by_email(email):
    student = student_dict.get(email)
    
    if student is None:
        print("Student not found.")
        return None
    
    return student

all_grades = set()

for student in student_dict.values():
    all_grades.update(student.grades)
    
print("Unique grades:", all_grades)

# 4: Tuple Practice

grades_t = student1.grades_tuple()

print("Tuple:", grades_t)

try:
    grades_t[0] = 100
except TypeError:
    print("Tuples are immutable")
    
# 5: List Operations

for student in [student1, student2, student3]:
    if student.grades: 
        student.grades.pop()
        
for student in [student1, student2, student3]:
    if student.grades:
        first_grade = student.grades[0]
        last_grade = student.grades[-1]
        
        print(f"{student.name}'s first grade: {first_grade}")
        print(f"{student.name}'s last grade: {last_grade}")
        
for student in [student1, student2, student3]:
    print(f"{student.name}: {len(student.grades)} total grades")

# 6: Bonus

# Validate each email using regex
emails = [
    student1.email,
    student2.email,
    student3.email
]

def is_valid_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email)
    
for email in emails:
    if is_valid_email:
        print(f"{email} is valid")
    else:
        print(f"{email} is invalid")
        
# Count grades above 90

count = 0

for student in [student1, student2, student3]:
    for grade in student.grades:
        if grade > 90:
            count += 1
            
print("Total grades above 90:", count)