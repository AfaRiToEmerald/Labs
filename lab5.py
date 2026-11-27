def caesar_cipher(text, step, mode='encrypt'):
    if not text:                                                                 #если строка пусатя
        return ""
        
    if mode == 'decrypt':                                                        #дешифратор
        step = -step
        
    result = []
    
    for char in text:
        if 'а' <= char <= 'я':                                                   #русский алфавит
            start = ord('а')
            new_char = chr(start + (ord(char) - start + step) % 32)
            result.append(new_char)

        elif 'А' <= char <= 'Я':
            start = ord('А')
            new_char = chr(start + (ord(char) - start + step) % 32)
            result.append(new_char)   

        elif 'a' <= char <= 'z':                                                  #английский алфавит
            start = ord('a')
            new_char = chr(start + (ord(char) - start + step) % 26)
            result.append(new_char)

        elif 'A' <= char <= 'Z':
            start = ord('A')
            new_char = chr(start + (ord(char) - start + step) % 26)
            result.append(new_char)
            
        else:                                                                      #спец символ
            result.append(char)
            
    return "".join(result)

user_text = input("Введите строку для обработки: ")                                #интерфейс
k = int(input("Введите шаг сдвига (k): "))
action = input("Выберите действие (1 - зашифровать, 2 - расшифровать): ").strip()

if action == '1':
    encrypted = caesar_cipher(user_text, k, mode='encrypt')                        #код дешифровки
    print(f"\nЗашифрованная строка: {encrypted}")
elif action == '2':
    decrypted = caesar_cipher(user_text, k, mode='decrypt')
    print(f"\nРасшифрованная строка: {decrypted}")
else:
    print("\nОшибка: неверно выбрано действие!")
