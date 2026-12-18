units=int(input("enter electricity unit"))
bill= 0
if units <= 100:
   bill=unit*2

elif units <= 200:
    bill=(100*2)+(units-100)*3

else:
    bill=(100*2)+(100*3)+(units-200)*5

    print("total electricity bill=",bill)