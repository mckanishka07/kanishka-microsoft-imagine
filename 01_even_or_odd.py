"""Read an integer and report whether it is even or odd."""

number = int(input("Enter an integer: "))

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")
