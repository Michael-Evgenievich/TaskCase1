import os

# Функция для сдвига одного символа по правилам шифра Виженера
# ch — символ для обработки, k_shift — величина сдвига (от буквы ключа), mode — направление: 1 = шифрование, -1 = расшифровка
def shift_char(ch, k_shift, mode):
    # Границы диапазонов кириллицы в Unicode: строчные и заглавные буквы
    base_low, end_low = ord('а'), ord('я')
    base_up, end_up = ord('А'), ord('Я')
    code = ord(ch)

    # Обработка строчных букв: вычисляем новый символ с учётом сдвига и длины алфавита (32 буквы)
    if base_low <= code <= end_low:
        sz = end_low - base_low + 1  # размер алфавита для строчных
        off = code - base_low       # позиция буквы в алфавите (0–31)
        new_off = (off + mode * k_shift) % sz  # новый индекс с циклическим переносом
        return chr(base_low + new_off)

    # Обработка заглавных букв: аналогично, но в своём диапазоне
    if base_up <= code <= end_up:
        sz = end_up - base_up + 1  # размер алфавита для заглавных
        off = code - base_up
        new_off = (off + mode * k_shift) % sz
        return chr(base_up + new_off)

    # Если символ не кириллическая буква — возвращаем его без изменений
    return ch

# Основная функция шифрования/расшифровки
# text — исходная строка, key — ключ, decrypt — флаг: True = расшифровка, False = шифрование
def vig(text, key, decrypt=False):
    # Оставляем в ключе только буквы и приводим к нижнему регистру
    k = ''.join(c.lower() for c in key if c.isalpha())
    # Если в ключе не осталось букв — возвращаем текст без изменений
    if not k:
        return text

    # mode: -1 для расшифровки, 1 для шифрования
    mode = -1 if decrypt else 1
    ki = 0  # индекс текущей буквы ключа
    res = []  # список для сборки результата

    for c in text:
        if c.isalpha():
            # Берём букву ключа (по кругу)
            kc = k[ki % len(k)]
            # Вычисляем сдвиг, сколько позиций от «а» до этой буквы ключа
            k_shift = ord(kc) - ord('а')
            # Применяем сдвиг к символу текста
            res.append(shift_char(c, k_shift, mode))
            ki += 1  # переходим к следующей букве ключа
        else:
            # Убераем небуквенные символы из шифрования
            res.append(c)

    return ''.join(res)

if __name__ == '__main__':
    # Запрос пути к файлу (пример: C:\Users\имя пользователя\Desktop\имя папки\текстовый файл с расширением)
    p = input('Путь к файлу: ').strip()   
    # Проверка существования файла
    if not os.path.isfile(p):
        print('Файл не найден')
        exit(1)

    # Чтение содержимого файла (кодировка UTF‑8)
    with open(p, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    key = 'синергия'  # ключ шифрования

    # Построчная обработка: шифруем каждую строку и выводим результат
    for i, ln in enumerate(lines):
        ln = ln.rstrip('\n')  # убираем символ перевода строки
        enc = vig(ln, key, decrypt=False)  # шифрование
        print(f'{i+1}: {enc}')
