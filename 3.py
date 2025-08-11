a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))

if a < b or c > a:
    print("Using or operator.")
elif a > b and c < a:
    print("Using and operator.")
else:
    print("False")
