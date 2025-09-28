#problem:Finding the biggest number out of 3 given numbers
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
num3=float(input("Enter third number: "))
if num1>=num2 and num1>=num3:
    print("The biggest number is:",num1)
elif num2>=num1 and num2>=num3:
    print("The biggest number is:",num2)
else:
    print("The biggest number is:",num3)
#Stop