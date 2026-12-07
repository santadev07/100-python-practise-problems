#Write a program that will tell whether the given year is a leap year or not.
N = int(input("Enter a year: "))
if (N%400 == 0):
    print("leap year")
elif (N%100 == 0):
    print("Not Leap Year")
elif N % 4 == 0:
    print("Leap Year")
else:
    print("Not a leap year")        