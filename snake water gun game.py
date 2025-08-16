import random
'''
1 for snake 
-1 for water
0 for gun



'''

computer = random.choice([-1 ,0,1])
youstr = input("Enter your choice:  ")
youDict ={"S": 1, "W": -1, "g": 0}
reverseDict = {1: "snake" , -1: "water" , 0: "gun"}

youstr = youDict[youstr]

print(f"you chose {reverseDict[youstr]}\ncomputer chose {reverseDict[computer]}")

if (computer == youstr):
    print("Its a draw")

else:
    if(computer ==-1 and youstr ==1):
        print("you win!")
    
    elif(computer ==-1 and youstr ==0):
        print("you lose!")
    
    elif(computer ==1 and youstr ==-1):
        print("you lose!")
    
    elif(computer ==1 and youstr ==0):
        print("you win!")
    
    elif(computer ==0 and youstr ==-1):
        print("you lose!")
    
    elif(computer ==0 and youstr ==1):
        print("you win!")
   

    else:
        print("something wint wrong")




# if((computer - you ) == -1 or (computer -youu) ==2):
    #  print ("you lose")
# else :
#    print("you win") 

