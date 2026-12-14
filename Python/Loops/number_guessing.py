secret = 7

while True:
    guess = int(input("Guess the number: "))

    if guess == secret:
        print("Correct guess!")
        break
    elif guess < secret:
        print("Try a higher number")
    else:
        print("Try a lower number")
