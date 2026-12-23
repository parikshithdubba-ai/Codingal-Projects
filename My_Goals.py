print("=================================================")
print("    Welcome To Your Personal Goal Display!")
print("=================================================")

import time

User_Name = input("Please enter your name: ")
Goals = input("Please enter your goal: ")
Target_Date = input("Please enter The time you want to achieve it: ")
Daily_Time = input("Please enter The time you want to spend to achieve it: ")

print("=================================================")
print("             Your Personal Goal ")
print("=================================================")
print("\nName: ", User_Name)
print("Goal: ", Goals)
print("Target Date: ", Target_Date)
print("Daily Time: ", Daily_Time)

print("=================================================")
print("                   PROGRESS")
print("=================================================")
print("Your goal is: ", Goals)
print("Stats ", end ="You didn't start yet")
print("\nReminder : ", end ="Don't forget to work on your goal today!")
print("\n",User_Name,"'s goal is: ", Goals,"\n Time To achieve it is: ", Target_Date, "\n and the daily time is: ", Daily_Time)
