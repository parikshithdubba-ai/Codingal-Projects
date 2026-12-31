print("===============================================")
print("            Swim Entry Check")
print("===============================================")

Age_Check = int(input("\nHow old are you? "))
Can_Swim_25m = input("\nCan You Swim 25 meters (yes / no)? ").strip().lower()
Is_Adult= input("\nIs An Adult With You (yes / no)? ").strip().lower()

print("============Entry Decision=============")

if Age_Check < 4:
    print("\nAge Group: Toddler")
if Age_Check < 12:
    print("\nAge Group: Child")
if Age_Check < 18:
    print("\nAge Group: Teen")
else:
    print("\nAge Group: Adult")

if Can_Swim_25m == "yes" and Is_Adult == "yes":
    print("Deep End: Allowed-You can Swim in the Deep end of the pool and a Adult is there with you")
if Age_Check < 12 or Age_Check < 18 and Can_Swim_25m == "yes":
    print("Deep End: Allowed-You can Swim in the Deep end of the pool")
if Age_Check > 18:
    print("Deep End: Allowed-You can Swim in the Deep end of the pool")
if Age_Check < 4 and Is_Adult == "yes":
    print("Shallow Side:Allowed-You can swim but you have to stay in the Shallow side and a Adult is there with you")
if not Is_Adult == "yes" and Age_Check < 9:
    print("Pool: Not Allowed-You are NOT Allowed To Swim In This Pool")
if Can_Swim_25m == "yes" and Is_Adult == "yes" or Age_Check > 9:
    print("Deep End: Allowed-You can Swim in the Deep end of the Pool")