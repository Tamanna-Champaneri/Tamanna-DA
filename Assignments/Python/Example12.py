''' 12) Write a Python program to sum of three given integers. However, if
two values are equal sum will be zero.   '''

no1=int(input("Enter number1: "))
no2=int(input("Enter number2: "))
no3=int(input("Enter number3: "))

sum=no1+no2+no3


if no1==no2 or no2==no3 or no3==no1:
    print(f"0")
else:
    print(f"Sum of three given integers are {sum}")
