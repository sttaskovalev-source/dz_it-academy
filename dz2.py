#robot 
rooms=[ ]
kolvo=0
n=list(map(int,input().split()))


while n:
    rooms.append(n)
    n=list(map(int,input().split()))
for room in rooms:
    for index,waste in enumerate(room):
        if waste==0:
            kolvo+=1
            room[index] = 1



print(rooms)
print(kolvo)