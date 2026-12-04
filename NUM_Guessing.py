#by while wit only three attempts 
import random
secret=random.randint(0,10)
attempts=3
while attempts>0:
    guess=int(input("Guess the number:"))
    
    if guess==secret:
        print("correct")
    elif guess>secret:
        print("too high") 
    else:
        print("too low")  
    attempts-=1
if attempts==0:
    print(f"you loose\t try again\t secret num={secret}")            
    

