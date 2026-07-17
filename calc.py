def calculator():
    a  = int(input("Enter first no ." , ))
    b = int(input("Enter sec no ."))
    operator = input("Enter operator (+ , - , * , / ):")

    if operator == "+":
        addition = a +b 
        print("Addition of a and b :" ,addition)
    elif operator == "-":
        subtract = a - b
        print("Subtraction of a and b :" , subtract)
    elif operator == "*":
        multi = a * b 
        print("Multiplication of a and b :" ,multi)
    elif operator == "/":
        div = a / b
        print("Division of a and b :" , div)
    else :
        print ("error")

calculator()
        