print("==================================================")
print("           Daily Activity Planner")
print("==================================================")

What_HW = int(input("How Many minutes does your HomeWork Take? "))

if What_HW >= 50:
    print("\nStart Home-Work Now")
    print("That's a Long Time!")
else:
    print("\nDo Home-Work Quickly")
    print("That's a Short Time")

Is_Free_Time = input("\nDo you have any Free time After The Home-Work?")

if Is_Free_Time.lower() == "yes":
    Free_Time = True
    Pick_Hobby = input("Pick A Hobby And Do it In Your Free Time: ")
else:
    Free_Time = False
    Pick_Hobby = "None"
    print("Contiue With Your Work ^_^")

print("\n==================================================")
print("              Daily Activity Planner              ")
print("==================================================")

print("Home-work Time:",What_HW)
print("Free Time:",Free_Time)
print("Hobby in Free Time:",Pick_Hobby)