class Student:
    amount_of_students = 0
    print("Hi")

    def __init__(self):
        Student.amount_of_students = Student.amount_of_students + 1
        self.height = 180

    def grow(self, height=120):
        self.height = height + 10


Nick = Student()
Kate = Student()
Max = Student()

print(Kate.height)
print(Nick.height)
print(Max.height)
print(Student.amount_of_students)

print(f"Max.height = {Max.height}")
print(Student.amount_of_students)

Max.grow()

print(f"Max.height = {Max.height}")
print(Student.amount_of_students)