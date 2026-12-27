class Student:
    college = "Unknown"

    @classmethod
    def change_college(cls, name):
        cls.college = name

    @classmethod
    def display_college(cls):
        print("College:", cls.college)


name = input("Enter college name: ")

Student.change_college(name)
Student.display_college()
