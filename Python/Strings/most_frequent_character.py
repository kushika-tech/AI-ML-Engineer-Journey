text = input("Enter a string: ")

frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

most_common = max(frequency, key=frequency.get)

print("Most frequent character:", most_common)
print("Frequency:", frequency[most_common])
