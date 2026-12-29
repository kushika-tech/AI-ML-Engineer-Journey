from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass


class Email(Notification):
    def send(self, message):
        print("Email sent:", message)


class SMS(Notification):
    def send(self, message):
        print("SMS sent:", message)


class Push(Notification):
    def send(self, message):
        print("Push notification sent:", message)


message = input("Enter your message: ")
choice = input("Choose notification (email/sms/push): ").lower()

if choice == "email":
    notification = Email()
elif choice == "sms":
    notification = SMS()
elif choice == "push":
    notification = Push()
else:
    print("Invalid notification")
    exit()

notification.send(message)
