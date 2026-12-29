"""Calculate the sum of integers from 1 to N using a loop."""

n = int(input("Enter a positive integer N: "))

if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0
    for number in range(1, n + 1):
        total += number
    print("Sum from 1 to", n, "=", total)
