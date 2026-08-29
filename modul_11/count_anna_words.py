file_name = 'anna_words.txt'
words = []
with open(file_name) as file:
    for word in file:
        words.append(word)
        
print(f'В файле {file_name} - {len(words)} слов')

# Используем чтение каждого слова, как отдельной строки
with open(file_name, 'r', encoding='utf-8') as file:
    words = [i.strip() for i in file.readlines()]

print(f'В файле {file_name} - {len(words)} слов, тип переменной words {type(words)}')

words_set = set(words)
print(f'Длина множества words - {len(words_set)} уникальных слов')

words_dict = dict(zip([j for j in words_set], [words.count(j) for j in words_set]))
sort_words_dict = sorted([(i, j) for i, j in words_dict.items()], reverse=True)

max_word = max(words_dict, key=words_dict.get)
print(f'Слово с максимальным числом вхождений: {max_word} - {words_dict.get(max_word)}')

print('Вариант для нескольких слов')

max_count = max(words_dict.values())
max_words = [i for i, j in words_dict.items() if j == max_count]
max_words_count = [(i,j) for i, j in words_dict.items() if i in max_words]
print(f'Слова с максимальным числом вхождений: {max_words_count}')
    
