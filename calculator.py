# project 02: simple calculatore 

print("=== simple python calculatore ===")

num1 = float(input("enter first number: "))
operatore = input("choose operation (+, -, *, /): ")
num2 = float(Input("enter second number: "))

if oprrator == "+":
  print("result:", num1 + num2)
elif operator == "-":
  print("result:", num1 - num2)
elif operator == "*":
  print("result:" , numm1 * num2)
elif oprrator == "/":
  if num != 0:
    print("result:", num1 / num2)
  else:
    print("error: cannot divide by zero!")
  else:
  print("invalid operator! please choose +, -, *,or /")
