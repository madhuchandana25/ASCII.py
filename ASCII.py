# ASCII.py
print("===== ASCII VALUE CONVERTER =====")

ch = input("Enter any character: ")

if len(ch) == 1 and ord(ch) < 128:
    print("Character:", ch)
    print("ASCII Value:", ord(ch))
else:
    print("Please enter only one ASCII character!")
