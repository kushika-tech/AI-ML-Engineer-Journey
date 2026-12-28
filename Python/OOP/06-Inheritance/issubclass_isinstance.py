class Person:
    pass


class Student(Person):
    pass


class Teacher(Person):
    pass


name = input("Enter student name: ")

s1 = Student()

print("Student is a Person:", isinstance(s1, Person))
print("Student is a Student:", isinstance(s1, Student))
print("Teacher is a Person:", issubclass(Teacher, Person))
print("Student is a Teacher:", issubclass(Student, Teacher))
print("Object belongs to Person:", isinstance(name, Person))
