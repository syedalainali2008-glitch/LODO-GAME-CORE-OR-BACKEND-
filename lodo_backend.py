import random
random=random.randint(1,6)
# LODO GAME 
user1=str(input("ENTER YOUR NAME PLAYER 1:"))
print("THROW YOUR DICE:",user1)
throw=str(input("WRITE THROW:"))
for i in range(1,7,1):
    print("PLEASE WAIT....")
print("THIS IS YOUR DICE ANSWER:",random)
if random==6:
    print("WELL DONE",user1,"YOU HAVE ANOTHER TURN")
    throw=str(input("PLEASE THROW AGAIN:"))
    import random
    random=random.randint(1,6)
    print("AFTER THROW AGAIN THIS IS YOUR VALUE :",random)
else:
    print("THIS IS YOUR DICE VALUE :",random)
import random 
random=random.randint(1,6)  
user2=str(input("NOW YOUR TURN PLAYER2 ENTER YOUR NAME:"))
print("THROW YOUR DICE:",user2)
throw=str(input("WRITE THROW:"))
for i in range(1,7,1):
    print("PLEASE WAIT....")
print("THIS IS YOUR DICE ANSWER:",random)
if random==6:
    print("WELL DONE",user2,"YOU HAVE ANOTHER TURN")
    throw2=str(input("PLEASE THROW AGAIN:"))
    import random
    random=random.randint(1,6)
    print("AFTER THROW AGAIN THIS IS YOUR VALUE :",random)
else:
    print("THIS IS YOUR DICE VALUE :",random)

import random
random=random.randint(1,6)
user3=str(input("NOW TURN OF PLAYER3 ENTER YOUR NAME:"))
print("THROW YOUR DICE:",user3)    
throw=str(input("WRITE THROW:"))
for i in range(1,7,1):
    print("PLEASE WAIT....")
print("THIS IS YOUR DICE:",random)
if random==6:
    print('WELL DONE',user3,"YOU HAVE ANOTHER TURN")
    throw=str(input("TRHOW AGAIN:"))
    import random
    random=random.randint(1,6)
    print("AFTER THROW AGAIN THIS IS YOUR VALUE :",random)
else:
    print("THIS IS YOUR DICE VALUE :",random)    
   
import random
random=random.randint(1,6)
user4=str(input("NOW TURN OF PLAYER4 ENTER YOUR NAME:"))
print("THROW YOUR DICE:",user4)    
throw=str(input("WRITE THROW:"))
for i in range(1,7,1):
    print("PLEASE WAIT....")
print("THIS IS YOUR DICE:",random)
if random==6:
    print('WELL DONE',user4,"YOU HAVE ANOTHER TURN")
    throw=str(input("THROW AGAIN:"))
    import random
    random=random.randint(1,6)
    print("AFTER THROW AGAIN THIS IS YOUR VALUE :",random)
else:
    print("THIS IS YOUR DICE VALUE :",random) 
