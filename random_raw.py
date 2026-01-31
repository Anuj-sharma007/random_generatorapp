import random 
while True:
    print("Random Generator".center(50))
    choice=input("Choose Option::\n1.Toss a coin \n2.Roll a dice \n3.Lucky Draw \n4.Rock Paper Scissors \n5.Exit \n")
    if choice=="1":
        print(random.choice(["Heads","Tails"]))
    elif choice=="2":
        print(random.choice([1,2,3,4,5,6]))
    elif choice=="3":
        print(random.randint(1,100))
    elif choice=="4":
        print(random.choice(["Rock", "Paper", "Scissors"]))
    elif choice=="5":
        break
    else:
        print("Invalid Option")
