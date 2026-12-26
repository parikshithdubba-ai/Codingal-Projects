print("===================================================")
print("              Agent Badge Creator")
print("===================================================")

A_Name = input("\nEnter Your Agent's Name Please:")
Ag_IQ = input("How much IQ does your Agent have?:")
Misson = input("How many missons did your Agent encounter?:")
Phisical = bool(input("Is your Agent Phisical True/False ?:"))
Speed = int(input("How fast is your Agent (digitaly(loading process))?:"))
Code = A_Name[0:3] +"-"+ Ag_IQ

print("                              Name",A_Name,(type(A_Name)))
print("                                   Ag_IQ",Ag_IQ,(type(Ag_IQ)))
print("\nMissons encountered ",Misson,(type(Misson)))
print("Phisical: ",Phisical,(type(Phisical)))
print("Speed: ",Speed," GHz ",(type(Speed)))