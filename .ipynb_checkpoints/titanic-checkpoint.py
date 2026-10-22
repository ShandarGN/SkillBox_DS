# Импорт библиотек 
import pandas as pd
import openpyxl as opxl
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

# Загрузка данных из excel и создание дата-фрейма 
df = pd.read_excel('titanic_smpl.xlsx')

# Создание списка названия колонок дата-фрейма
lst_df = df.columns.tolist()
print(lst_df)

# Подсчет пустых ячеек по каждой колонке в отдельной серии, перебор серии и отбор колонок с пропусками
df_null = df.isnull().sum()
# print(df_null)
print(len(df_null))
for key, value in df_null.items():
    if value == 0:
        df_null = df_null.drop(key)
# print(len(df_null))
print(df_null)

# Создание серии Возраст на основе колонки Age из дата-фрейма, создание счетчика значений и количества
data_age = df.loc[:, 'Age']
counter_age = Counter(data_age)
print(len(data_age))
print(len(counter_age), type(counter_age), counter_age)

# Передача серии на построение графика
plt.plot(data_age)
plt.show()

# Получение общей информации о дата-фрейме
df.info()

# Индексы названий колонок
print(df.columns)  

# Узнать свойство колонки
# Пример для числового столбца
print(df['Возраст'].dtype)  

# Получить список колонок и отобрать все с типом int64
lst_df = df.columns.tolist()
# print(lst_df)
for i in lst_df:
    # print(f'{i} - {df[i].dtype} - {type(df[i].dtype)} - {str(df[i].dtype)}') 
    print(i) if str(df[i].dtype) == 'int64' else None

# Получить список колонок с пропусками
df_null = df.isnull().sum()
for key, value in df_null.items():
    if value == 0:
        df_null = df_null.drop(key)
    else:
        print(key, df[key].dtype)