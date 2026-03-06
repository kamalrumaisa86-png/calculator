def add(a,b):
    return a+b
def substract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b != 0:
     return a/b
    else:
       return "Error cant be divided by zero"
    
num1 = float(input("Enter the first number"))
num2 = float(input("Enter the second number"))

calculate = (input("Choose the operator you desire(+,-,*,/): " ))    

if calculate == "+":
   print("Result: ", add(num1,num2))

elif calculate == "-":
   print("Result: ", substract(num1,num2))    

elif calculate == "*":
   print("Result: ", multiply(num1,num2))      

elif calculate == "/":
   print("Result: ", divide(num1,num2))      

else:
   print("Invalid operator")   