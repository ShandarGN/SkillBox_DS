age = 1006
town = 'Торжок'
beautiful = True

var = [age, town, beautiful]
var_dict = {'age' : age, 'town' : town, 'beautiful' : beautiful}

# var 1
print('var 1')
for i in var:
    print(isinstance(i, str))

# var 2
print('var 2')
for i,j in var_dict.items():
    print(f'Является ли переменная {i} строкой - {isinstance(j, str)}')

# var 3
print('var 3')
print('Переменная age является строкой', isinstance(age, str))
print('Переменная town является строкой', isinstance(town, str))
print('Переменная beautiful является строкой', isinstance(beautiful, str)) 

# Практическое задание 4

wight = float(input('Введите ширину комнаты:'))
height = float(input('Введите длина комнаты:'))
predel = 15
print(f'Параметры комнаты длина: {height} метров и ширина: {wight} метров')
S = wight * height
print(f'Площадь комнаты {S} кв. метров')
print(f'Площадь комнаты больше 15 кв. метров? {S > predel}')
