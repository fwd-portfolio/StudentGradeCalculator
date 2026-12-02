print("====================")
print("STUDENT CARD")
print("====================")

name=input("Enter Student Name:")
roll_num=int(input("Enter roll_number:"))

print("--------------------")

print("\nEnter marks out of 100:")
maths=float(input("Mathematics:"))
science=float(input("Science:"))
english=float(input("English:"))
hindi=float(input("Hindi:"))
computing=float(input("Computing:"))

total=maths+science+english+hindi+computing
per=total/5

print("--------------------")

print("Total:",total)
print("Percentage:",per)

print("====================")