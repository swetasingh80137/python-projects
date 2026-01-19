#FIBONACCI SERIES UPTO 10 NUMBERS (0,1,0+1=1,1+1=2)- cumulative
a=0
b=1
print(a)
print(b)
n=int(input("enter a number here:"))
if n==1:
    print(1)
else:
    for i in range(2,n):
        c = a + b
        a = b
        b = c
        print(c)


#Check if number is prime or not --
num= int(input("enter a number here"))
if num <= 1:
    print("it is not a prime no.")
else:
    for i in range (2,num):
        if num%i == 0:
            print ("number is not a prime number")
            break
    else:
        print("it is a prime no.")



#palindrome number -------12345654321, 131, 158757851, etc
num= int(input("enter a no. here"))
temp= num
reverse= 0
while (num>0):
    digit= num %10 #remainder
    reverse= reverse * 10 + digit
    num= num //10  #only quotient
if reverse== temp:
    print("it is palindrome")
else:
    print("it is not palindrome")



#Area calculator

print("******AREA CALCULATOR******")

while True:
    print("""press 1 to get area of square
    press 2 to get area of rectangle
    press 3 to get area of circle
    press 4 to get area of triangle""")

    choice = int(input("enter a number between 1-4:"))

    if choice == 1:
        while True:
            side = float(input("enter the length of one side"))
            area = side ** 2
            print("the area of square is", area)
            repeat = input("do you want to try again with square? (yes/no): ")
            if repeat == "no":
                break

    elif choice ==2:
        while True:
            length = float(input("enter the length of rectangle:"))
            width = float(input("enter the width of rectangle"))
            area = width * length
            print("the area of rectangle is", area)
            repeat = input("do you want to try again with rectangle? (yes/no): ")
            if repeat == "no":
                break

    elif choice == 3:
        while True:
                    radius = float(input("enter the radius if circle:"))
                    area = (22 / 7) * (radius ** 2)
                    print("the area of the circle is", area)
                    repeat = input("do you want to try again with circle? (yes/no): ")
                    if repeat == "no":
                        break

    elif choice == 4:
        while True:
            base = float(input("enter the base of the triangle:"))
            height = float(input("enter the height of triangle"))
            area = 0.5 * base * height
            print("the area of the triangle is", area)
            repeat = input("do you want to try again with triangle? (yes/no): ")
            if repeat == "no":
                break

    else:
        print ("invalid input")


    repeat1= input ("do you want to repeat the menu again: (yes/no)")
    if repeat1== "no":
        break








