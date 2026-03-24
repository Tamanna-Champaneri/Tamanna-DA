# 5) Write a Python program to get the Factorial number of given numbers.

num=int(input("Enter a number: "))
factorial=1

for i in range(1,num+1):
    factorial=factorial*i

print(f"Factorial of {num} is {factorial}")