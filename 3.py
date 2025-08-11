from datetime import date
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))

if a < b or c > a:
    print("Using or operator.")
elif a > b and c < a:
    print("Using and operator.")
else:
    print("False")

# NOT Equall to(!)

date1 = date(2025, 8, 11)

user_input = input("Enter a date in YYYY-MM-DD format: ")


year, month, day = map(int, user_input.split("-"))
date2 = date(year, month, day)


if date1 != date2:
    print(f"{date1} is NOT equal to {date2}")
else:
    print(f"{date1} is equal to {date2}")
