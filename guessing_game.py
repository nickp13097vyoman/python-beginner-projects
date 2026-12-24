import random

print("===welcome to the number guessing game ===")
print("i have chosen a secret number between 1 and 20.")

secret_number = random.randint(1, 20)
attempts = 0

while True:
  guess = int(input("enter your guess (1-20): "))
  attempts = attempts +  1

  if guess < secret_number:
    print("too low! try a higher number.")
  elif guess > secret_number:
    print("too high! try a lower number.")
  else:
    print("congratulations! you guessed it in", attempts, "attempts!")
    break
