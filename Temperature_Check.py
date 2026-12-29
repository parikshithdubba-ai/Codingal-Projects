print("=======================================")
print("           What To Wear?")
print("=======================================")

Temperature = int(input("What is the Temperature?"))

if Temperature >= 14:
    print("\nThere is Good Whether Today")
    Clothes = "Shirt or Something Normal"
    print("Wear a",Clothes)
if Temperature < 6:
    print("\nIt's kind of Cold")
    Over_Clothes = "A Coat"
    print("Wear A Sweater or A Coat")
if Temperature < 3:
    print("\nIt's Cold right now.")
    Over_Clothes = "A Jacket"
    print("Wear A Jacket")
else:
    print("\nWear Something Normal")

Is_Raining = input("Is it Raining Today?")

if Is_Raining.lower() == "yes":
    Raining = True
    Extra = "Umberrala or Raincoat"
    print("Bring An Umberrala or A Raincoat")
else:
    Extra = None
    Raining = False

Wind_Speed = int(input("What's The Speed of The Wind, Km/h ?"))
if Wind_Speed >= 20:
    print("It's Windy Today")
    Over_Clothes = "Windbreaker"
    print("Wear A Windbreaker over You")

else:
    print("It's Calm Today")

Puddels = input("Are There Puddels in The ground?")

if Puddels.lower() == "yes":
    Is_Puddels = True
    Shoes = "Boots"
    print("Wear Boots")
else:
    Shoes = "Normal Shoes"
    print("Wear normal Shoes")
    Is_Puddels = False

print("\n===============================================")
print("               What To Wear")
print("===============================================")
print("\nClothes:",Clothes)
print("\nRaining:",Raining)
print("\nExtra:",Extra)
print("\nOver-Clothes:",Over_Clothes)
print("\nWind-Speed:",Wind_Speed,end = " km/h")
print("\nPuddels:",Is_Puddels)
print("\nShoes:",Shoes)
print("          !Enjoy your Day-Out!")
