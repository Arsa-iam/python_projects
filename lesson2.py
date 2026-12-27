# heelo python, this is step two to dream life
name = input("Как тебя зовут")
age = int(input("Сколько тебе лет?"))

print("Привет,",name)
print("Через год тебе будет:", age + 1)

salary = float(input("Введи желаемую зарплату в долларах: "))
print("За 12 месяцев это:",salary * 12)

savings = float(input("Сколько у тебя сейчас накоплений в доларах? "))
monthly = float(input("Сколько откладываешь в месяц в доларах? "))

print("За год ты накопишь:", monthly * 12)
print("С учётом текущих накоплений через год будет:", savings + monthly *12)