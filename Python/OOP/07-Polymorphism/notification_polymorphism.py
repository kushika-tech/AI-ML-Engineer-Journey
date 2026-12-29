class Email:
    def send(self, message):
        print("Email notification:", message)


class SMS:
    def send(self, message):
        print("SMS notification:", message)


class PushNotification:
    def send(self, message):
        print("Push notification:", message)


message = input("Enter notification message: ")
choice = input("Choose notification (email/sms/push): ").lower()

if choice == "email":
    notification = Email()
elif choice == "sms":
    notification = SMS()
elif choice == "push":
    notification = PushNotification()
else:
    print("Invalid notification type")
    exit()

notification.send(message)
