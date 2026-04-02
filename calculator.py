a = input("Enter 1st no:")
b = input("Enter 2nd no:")
operator = input("Enter operator(+,-,*,/,%):")

a = int(a)
b = int(b)

if operator == '+':
   print(a + b)

elif operator == '-':
   print(a - b)

elif operator == '*':
   print(a * b)

elif operator == '/':
   print(a / b)

elif operator == '%':
   print(a % b)

else:
   print("not valid")
