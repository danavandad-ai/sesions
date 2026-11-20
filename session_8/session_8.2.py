number=0
i= 4

while i != number:
    number=int(input("enter your guess : ")) 
    if number == i:
        print(" you won")
    else:
        number=int(input("try again"))
else:
    print("end of the game")
