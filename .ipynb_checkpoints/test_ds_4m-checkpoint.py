# # Посторение графика
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# data = np.random.randint(0, 100, size=20)
# print(type(data), len(data))

# plt.plot(data)
# plt.show()

# # ------------
# # Импорт данных из excel
# import pandas as pd
# import openpyxl as opxl

# # Читаем файл
# df = pd.read_excel('titanic_smpl.xlsx', nrows=1000, sheet_name='titanic_smpl', skiprows=1)

# # Смотрим, что получилось
# print(df.head())  # Первые 5 строк
# # print(df.info())  # Информация о колонках и типах данных

# # ------------
# # Импорт данных из excel с простой статистикой
# import pandas as pd
# import openpyxl as opxl

# # 1. Загружаем данные с первого листа
# df = pd.read_excel('titanic_smpl.xlsx')

# # Печать даныых дата фрейма
# print(df.dtypes)
# print(df.PassengerId)
# plt.plot(df.PassengerId)
# plt.show()

# # 2. Быстрая проверка: что у нас внутри?
# print("Размер данных:", df.shape)
# print("\nПервые 3 строки:")
# print(df.head(3))
# # print("\nИнформация о колонках:")
# # print(df.info())
# print("\nОписательная статистика:")
# print(df.describe())
# # Проверка качества данных
# print("Пропуски:", df.isnull().sum())
# print("Дубликаты:", df.duplicated().sum())

# # Анализ: средняя, медиана, мода
# print("Среднее:", df['SP_F'].mean())
# print("Медиана:", df['SP_F'].median())
# print("Мода:", df['Fare_class'].mode())
