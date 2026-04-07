import random
computer=random.randrange(1,101)
print("You have 5 chance to guess the correct number from 1 to 100")
def guess_the_number():
   for i in range(4,-1,-1):
       user=int(input("Enter the number: "))
       if(user<1 or user>100):
           print("Number is not in range of 1-100")
           print("chance left= ",+i)
       elif(user==computer):
           print("You won")
           return
       elif(user>computer):
           print("Your number is high")
           print("chance left= ",+i)
       elif(user<computer):
           print("Your number is low")
           print("chance left= ",+i)
   print("You Lost")
   print("The correct number was: ",+computer)
          
guess_the_number()
    