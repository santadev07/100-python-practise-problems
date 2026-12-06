#Write a program that will reverse a four digit number.Also it checks whether the reverse is true.
N = int(input("Write four digit number: ")) 
ORIGNAL = N
REVERSE = 0
while (N > 0):
    DIGIT = N % 10                      #Extracting the last digit of the number = %
    REVERSE = (REVERSE * 10) + DIGIT    #Building the reverse number
    N = N // 10                         #Remove the last digit from the number = //
if (ORIGNAL == REVERSE):
    print("Palindrome")
else:
    print("Not Palindrome")        