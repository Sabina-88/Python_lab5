# Лабораторна робота №5
# Варіант 1
# Запис та читання текстового файлу

# Введення тексту
text = input("Введіть текст для запису у файл: ")

# Запис у файл
with open("file.txt", "w", encoding="utf-8") as file:
    file.write(text)

# Читання з файлу
with open("file.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Виведення результату
print("Вміст файлу:")
print(content)