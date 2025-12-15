import random
a=random.randint(1,20)
b=22
count=0
while a!=b:
    b=int(input("Guess the random number from 1-20: "))
    count=count+1
    if a==b:
        print("You guessed it correct")
        print("Yow guessed in ",count," attempt(s)")
        break
    else:
        print("Try again")
        if a>b:
            print("Think bigger")
        else:
            print("Shift a little behind")