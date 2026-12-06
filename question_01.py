# Question 1: User will input (3 ages). Find the oldest one .
Age1 = int(input("Enter the first age: "))
Age2 = int(input("Enter the second age: "))
Age3 = int(input("Enter the third age: "))
if Age1 >= Age2 and Age1 >= Age3:
    print("The oldest age is:", Age1)
elif Age2 >= Age1 and Age2 >= Age3:
    print("The oldest age is: ", Age2)
else:
    print("The oldest age is:", Age3)    
    
