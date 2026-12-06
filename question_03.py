#User will input (2numbers).Write a program to swap the numbers
A = int(input("Enter Value num 1: "))
B = int(input("Enter Value num 2: "))
temp = A                             #temp = Temporary Variable
A=B
B=temp
print("After Swapping Value num 1 is :", A)
print("After Swapping Value num 2 is :", B)
