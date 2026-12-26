print("===============================================================")
print("     Create a Student School Member badge")
print("===============================================================")

F_Member_name = input("Enter your First name e.g. Ryan: ") 
L_Member_name = input("Enter your Last name e.g. Smith: ")
Age = input("How old are you e.g. 12," + F_Member_name + "?: ")
Club = input("What club are you in, " + F_Member_name + "?: ")
School_Type = input("Primary or Secondary e.g Primary School : ")
School = input("What School do you go to, " + F_Member_name + "?: ")
Class = input("What class are you in? e.g. 5th: ")
print("Your access code is = " + F_Member_name[0] + L_Member_name[0] + "-" + Age + "-" + School_Type[0] + School[0:3] + Class[0])
Access_Code = F_Member_name[0] + L_Member_name[0] + "-" + Age + "-" + School_Type[0] + School[0:3] + Class[0]


print("===============================================================")
print(   F_Member_name + " " + L_Member_name + "'s Student badge")
print("===============================================================")

print("\n                 Name: " + F_Member_name + " " + L_Member_name)
print("                                         Age: " + Age +" years")
print("School: " + School)
print("School Type: " + School_Type)
print("Club: " + Club)
print("Class: " + Class)
print("Access Code: " + Access_Code)

