#poezda
def train_shedule(start,count):
    for i in range(count):
        yield start+5*i 
    
    print("Все поезда ушли")
    
for t in train_shedule(15, 3):
    print(f"Поезд в {t} мин")
