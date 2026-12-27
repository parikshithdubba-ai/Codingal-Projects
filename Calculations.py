print("=======================================")
print("    Classroom Points Calculator")
print("=======================================")

Team = 82
Team2 = 102
Team3 = 78
Team4 = 96
Team5 = 108

Total = Team + Team2 + Team3 + Team4 + Team5
Average = Total/5
Stars_per_Point = 3
Stars_ = Total * Stars_per_Point
Epic_Stars = Stars_//100
Stars = Epic_Stars % 100

print("\nTotal Points:",Total)
print("Average Points:",Average)
print("Epic Stars:",Epic_Stars)
print("Stars:",Stars)

Last_Week = 390

print("\nBetter Than Last Week?",Total > Last_Week)
print("Same as Last Week",Total == Last_Week)
print("At Least as Good", Total >= Last_Week)

Total += 50
print("\nTotal After Bonus",Total)

Total -= 25
print("Total After Missed Tasks",Total)

Stars_ = Total * Stars_per_Point
Epic_Stars = Stars_//100
Stars = Epic_Stars % 100
print("\nTotal Epic Stars:",Epic_Stars)
print("Stars:",Stars)
print("Total Stars:",Stars_)

print("\nKey: 100 Stars = 1 Epic Star")