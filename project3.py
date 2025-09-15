#number guessing
import random

rannum=random.randrange(1,100)
print("guess the number")
userinput=int(input("what is the number"))

if userinput > rannum:
    print(rannum)
    print("the number is too high")

elif userinput< rannum:
    print(rannum)
    print("the number is too low")
else:
    print(rannum)
    print("u r right")