"""Print the multiplication table of a number."""

number = int(input("Enter a number: "))

for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")
