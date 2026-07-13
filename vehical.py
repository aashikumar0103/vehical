choice=int(input("Select your ride by entering the number: \n1.bike \n2.car"))
if(choice==1):
    choice2=int(input("Enter your choice of ride for bike: \n1.scooter \n2.scooty"))

    if(choice2==1):
        print("You have selected scooter.")
    else:
        print("You have selected scooty.")

elif(choice==2):
    choice2=int(input("Enter your choice of ride for car: \n1.sedan \n2.suv"))

    if(choice2==1):
        print("You have selected sedan.")
    else:
        print("You have selected suv.")

else:
    print("Invalid Choice! Please select a number from 1 to 2.")