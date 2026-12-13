text = input("Enter an expression: ")

stack = []

for ch in text:
    if ch == "(":
        stack.append(ch)
    elif ch == ")":
        if not stack:
            print("Not Balanced")
            break
        stack.pop()
else:
    if len(stack) == 0:
        print("Balanced")
    else:
        print("Not Balanced")
