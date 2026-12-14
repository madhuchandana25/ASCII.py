# ASCII.py
print("25331A05P0 || Ascii values converter")
print("1. Character to ASCII")
print("2. ASCII to Character")
choice = int(input("\nEnter your choice: "))
if choice == 1:
    ch = input("Enter a character: ")
    if len(ch) == 1 and ord(ch) < 128:
        print("ASCII Value:", ord(ch))
    else:
        print("Please enter one valid ASCII character.")
elif choice == 2:
    num = int(input("Enter an ASCII value (0-127): "))
    if 0 <= num <= 127:
        print("Character:", chr(num))
    else:
        print("Please enter a value between 0 and 127.")
else:
    print("Invalid choice!")
