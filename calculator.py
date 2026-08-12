num1 = 0
num2 = 0 
endresult = 0

print("What operation do you want to do?")
op = input("Pick from +, -, /, *: ")

print("What is the first number of your operation")
num1 = int(input("Input number 1: "))
num2 = int(input("Input number 2: "))

if op == "+":
    endresult = num1 + num2
elif op == "-":
    endresult = num1 - num2 
elif op == "/":
    endresult = num1 / num2
else:
    endresult = num1 * num2  

print(endresult)
    