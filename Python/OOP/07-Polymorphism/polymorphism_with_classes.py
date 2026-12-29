class India:
    def language(self):
        print("India has many languages")


class Japan:
    def language(self):
        print("Japanese is widely spoken in Japan")


class France:
    def language(self):
        print("French is widely spoken in France")


def show_language(country):
    country.language()


choice = input("Enter country (India/Japan/France): ").lower()

if choice == "india":
    obj = India()
elif choice == "japan":
    obj = Japan()
elif choice == "france":
    obj = France()
else:
    print("Invalid country")
    exit()

show_language(obj)
