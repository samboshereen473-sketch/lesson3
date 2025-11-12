num1 = int(input("Enter your number: "))
num2 = int(input("Enter your number: "))
operators = input("choose your operator (+,-,*,/):")

result = 0
try: #try the blocks from the code below

    if operator == "/": # type: ignore #if operator is divide, you shouldn't divide by 0
      result = num1 / num2
    elif operator == "*": # type: ignore #if operator is multiply, multiply numbers
       result = num1 * num2
    elif operator == "-": # type: ignore #if operator is subtraction, subtract numbers
       result = num1 - num2
    elif operator == "+": # type: ignore #if operator is addition, add number
       result = num1 + num2
except ZeroDivisionError: #exception and error handling
 print("please enter a valid number")

print(result)








# research on type of Errors/Exception in python