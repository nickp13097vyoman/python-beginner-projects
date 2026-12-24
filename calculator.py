# project 02: simple calculatore 

print("=== simple python calculatore ===")

num1 = float(input("enter first number: "))
operator = input("choose operation (+, -, *, /): ")
num2 = float(input("enter second number: "))

if oprrator == "+":
  print("result:", num1 + num2)
elif operator == "-":
  print("result:", num1 - num2)
elif operator == "*":
  print("result:" , num1 * num2)
elif oprrator == "/":
  if num2 != 0:
    print("result:", num1 / num2)
  else:
    print("error: cannot divide by zero!")
  else:
    print("invalid operator! please choose +, -, *,or /")
