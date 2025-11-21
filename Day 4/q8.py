#calculator

x = int(input("Enter a number "))
y = int(input("Enter a number "))
o = (input("Enter an Operand "))

def calculator(x,y,o):
    if o == "+":
       return x+y
    elif  o == "-":
       return x-y
    elif  o == "*":
       return x*y
    elif o == "/":
      return x/y
  
print(calculator(x, y, o))