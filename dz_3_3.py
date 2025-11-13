visitors=[]
def register_visitor(name, age, visit=[]):
    global visitors
    if visit:
        visitors.append(visit)
    if age>17:
        data={name:'name',age:age}
        visitors.append(data)
    else:
        print(name,'Доступ запрещён')
    return visitors

visitors = register_visitor('Аня', 20,) 
visitors = register_visitor('Петя', 17) #Доступ запрещён
print(visitors) # [{'name': 'Аня', 'age': 20}]