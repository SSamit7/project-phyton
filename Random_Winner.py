import random
list_of_Patipicant=[]
number_of_participant=0
while True:
    name=input("Enter participate name ")
    number_of_participant+=1
    list_of_Patipicant.append(name)
    if number_of_participant ==5:
        break
print("The Winner is :")
print(random.choice(list_of_Patipicant))
