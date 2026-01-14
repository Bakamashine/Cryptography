russianList = list("абвгдежзийклмнопрстуфхцчшщьыъэюя")
cryptMode = input("[E]ncrypt|[D]ecrypt: ").upper()
if cryptMode not in ["E", "D"]:
    print("Error: mode is not found!")
    raise SystemExit
key = input("Введите ключ: ").lower()
startMessage = list(input("Введите текст: ").lower())
# key = "вагон"
# startMessage = list("ООЗЦБККГДХБ".lower())

for symbol in startMessage:
    if symbol not in russianList:
        startMessage.remove(symbol)


def encrypt(message: list[str], key: str):
    final = []
    count = 0
    for index, symbol in enumerate(message):
        final_table = []
        temp_list = []
        temp1 = russianList.index(symbol)
        temp2 = russianList.index(key[count])
        for n in range(len(russianList)):
            if n >= temp2:
                final_table.append(russianList[n])
            else:
                temp_list.append(russianList[n])
        for n in temp_list:
            final_table.append(n)

        count = (count + 1) % len(key)
        final.append(final_table[temp1])
    return final


def encryptDecrypt(mod: bool, message: list[str], key: str):
    final = []
    count = 0
    for index, symbol in enumerate(message):
        final_table = []
        temp_list = []
        temp1 = russianList.index(symbol)
        temp2 = russianList.index(key[count])
        for n in range(len(russianList)):
            if n >= temp2:
                final_table.append(russianList[n])
            else:
                temp_list.append(russianList[n])
        for n in temp_list:
            final_table.append(n)
            # count = (count+1) % len(key)
        if mod:
            final.append(final_table[temp1])
        else:
            # temp3 = (temp1 - temp2) % len(russianList)
            temp3 = final_table.index(symbol)
            final.append(russianList[temp3])
        count = (count + 1) % len(key)
    return final


# print(encrypt(startMessage, key))
print(encryptDecrypt(cryptMode == "E", startMessage, key))
