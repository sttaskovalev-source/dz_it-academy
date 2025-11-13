#etazhi
n=int(input())
print(n//5,"Этаж")
if n%5==1 or n %5==5:
    print("Лифт рядом")
elif n>100 or n<1:
    print("Такой квартиры не существует")
else:
    print(n%5+1,"Номер квартиры")