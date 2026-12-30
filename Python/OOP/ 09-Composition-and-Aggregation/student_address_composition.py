class Address:
    def __init__(self, city, state, pincode):
        self.city = city
        self.state = state
        self.pincode = pincode

    def display(self):
        print("City:", self.city)
        print("State:", self.state)
        print("Pincode:", self.pincode)


class Student:
    def __init__(self, name, city, state, pincode):
        self.name = name
        self.address = Address(city, state, pincode)

    def display(self):
        print("Student Name:", self.name)
        print("Address:")
        self.address.display()


name = input("Enter student name: ")
city = input("Enter city: ")
state = input("Enter state: ")
pincode = input("Enter pincode: ")

student = Student(name, city, state, pincode)
student.display()
