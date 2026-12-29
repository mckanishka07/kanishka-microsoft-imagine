"""Calculate the factorial of a non-negative integer using a while loop."""

n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Factorial is not defined for negative integers.")
else:
    factorial = 1
    counter = 1

    while counter <= n:
        factorial *= counter
        counter += 1

    print(f"{n}! = {factorial}")
