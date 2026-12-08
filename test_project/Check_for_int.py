# Код для проверки элементов под требования типа данных int в датасете 

# Функция выделения нецифровой подстроки
def korr_str_for_num(str_korr):
  lst_num = ['1', '2', '3', '4','5', '6', '7', '8', '9', '0']
  char_del = str_korr
  for i in lst_num:
    char_del = char_del.replace(i,'')
  return char_del if char_del != '' else False

# Список с разными значениями для проверки и проверка
str = ['123.45', '123 45', '123a45', '$123465', '', '12345']
for i in str:
    if i == '':
        i = 0 # Вставка значения вместо пустоого значения
        print(i, type(i))
        continue
    # if '.' in i:
    #     i = int(i.replace('.',''))
    #     print(i, type(i))
    #     continue
    # if ' ' in i:
    #     i = int(i.replace(' ',''))
    #     print(i, type(i))
    #     continue
    if korr_str_for_num(i):
        i = int(i.replace(korr_str_for_num(i),''))
        print(i, type(i))
        continue
    i = int(i)
    print(i, type(i))

# Функция для проверки наличия нецировых символов, принимает строку (str_check), возвращает True или False (наличие или нет)
def check_num(str_check):
  lst_num = ['1', '2', '3', '4','5', '6', '7', '8', '9', '0']
  for i in lst_num:
    str_check = str_check.replace(i,'')
  return len(str_check) == 0

# Функция выделения нецифровой подстроки
def korr_str_for_num(str_korr):
  lst_num = ['1', '2', '3', '4','5', '6', '7', '8', '9', '0']
  char_del = str_korr
  for i in lst_num:
    char_del = char_del.replace(i,'')
  return char_del if char_del != '' else False

str_a = '458598'
print('1:',str_a)
print('2:',check_num(str_a))
print('3:',korr_str_for_num(str_a))
str_a = str_a.replace(korr_str_for_num(str_a),'') if korr_str_for_num(str_a) else str_a
print('4:',str_a)