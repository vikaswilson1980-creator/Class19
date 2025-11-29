import random
while True:
    useraction=(input("Enter you choice:(Rock,Paper,Sicssor):"))
    posibleaction=["Rock","Paper","Sicssor"]
    computeraction=random.choice(posibleaction)
    print(f"\n Your choice {useraction},Computer choice {computeraction}\n")
    if (useraction == computeraction):
        print(f"Both the player selected {useraction}.Its a tie.")
    elif (useraction == "Rock"):
        if (computeraction == "Sicssor"):
            print("Rock slashes the sicssor. You win")
        else:
            print("Paper cover the rock .You lose")
    elif(useraction == "Paper"):
        if (computeraction == "Rock"):
            print("Paper cover the rock. You win")
        else:
            print("Sicssor cuts the paper. You lose")
    elif(useraction == "Sicssor"):
        if (computeraction == "Paper"):
            print("Sicssor cuts the paper. You win")
        else:
            print("Rock smashes the Sicssor. You lose")
    playagain=(input("Enter your choice:"))
    if (playagain != "Yes"):
        break
