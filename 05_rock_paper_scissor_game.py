import random
item_list=['rock','paper','scissor']
print("Enter a choice between rock, paper and scissors")
user_list=input("Enter your coice: ")
computer_list=random.choice(item_list)
print("Computer choice: ",computer_list)
if(user_list==computer_list):    
    print("Draw")
elif(user_list=='rock' and computer_list=='paper'):
    print("Computer won")
elif(user_list=='rock' and computer_list=='scissor'):
    print("You won")
elif(user_list=='paper' and computer_list=='rock'):
    print("You won")
elif(user_list=='paper' and computer_list=='scissor'):
    print("You won") 
elif(user_list=='scissor' and computer_list=='paper'):
    print("You won")
elif(user_list=='scissor' and computer_list=='rock'):
    print("Computer won") 
