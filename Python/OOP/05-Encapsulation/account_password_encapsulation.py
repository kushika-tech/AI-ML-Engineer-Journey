class Account:
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    def verify_password(self, password):
        return self.__password == password

    def change_password(self, old_password, new_password):
        if self.verify_password(old_password):
            if len(new_password) >= 6:
                self.__password = new_password
                print("Password changed successfully")
            else:
                print("Password must contain at least 6 characters")
        else:
            print("Incorrect old password")


username = input("Enter username: ")
password = input("Create password: ")

account = Account(username, password)

old_password = input("Enter old password: ")
new_password = input("Enter new password: ")

account.change_password(old_password, new_password)
