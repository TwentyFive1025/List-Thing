import random
import time


RN1 = [random.randint(0, 100) for _ in range (10)]
RN2 = [random.randint(0, 100) for _ in range (10)]


print(RN1)
time.sleep(2)
print(RN2)
time.sleep(6)
#SupersuperEasterEgg:)
print("EasterEgg:)")
time.sleep(2)


listik = list(set(RN1) ^ set(RN2))


print(listik)



time.sleep(2)



list_thing = ['арбуз', 'банан', 'яблоко', 'да', 'сын', 'собака', 'адские десантники']
filtr_thing = [word for word in list_thing if len(word) > 3]


print(filtr_thing)