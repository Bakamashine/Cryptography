# 
# russianList = list("абвгдежзийклмнопрстуфхцчшщъыьэюя")
russianList = list("абвгдежзийклмнопрстуфхцчшщыьэюя")
cryptMode = input("[E]ncrypt|[D]ecrypt: ").upper()
if cryptMode not in ["E", "D"]:
    print("Error: mode is not found!")
    raise SystemExit

key = input("Введите ключ: ").lower()
startMessage = list(input("Write the message: ").lower())
# startMessage = list(
#     "В связи с создавшимся положением отодвигаем сроки возвращения домой Рамзай".lower()
# )
for symbol in startMessage:
    if symbol not in russianList:
        startMessage.remove(symbol)

MOD = 31


# l=m+k если <31
# l=m+k-31 если >=31
def encrypt(message: list[str], key: str):
    final = []
    count = 0

    for index, symbol in enumerate(message):
        temp1 = russianList.index(symbol)
        temp2 = russianList.index(key[count])

        result = (temp1 + temp2) % MOD
        final.append(result)
        count = (count + 1) % len(key)

    for n in range(len(final)):
        temp = russianList[final[n]]
        final[n] = temp
    return final


def encryptDecrypt(mode: bool, message: list[str], key: str) -> list:
    final = []
    count = 0
    for index, symbol in enumerate(message):
        temp2 = russianList.index(key[count])
        temp1 = russianList.index(symbol)
        result = 0
        if mode:
            # encrypt
            result = (temp1 + temp2) % MOD
        else:
            # decrypt
            result = (temp1 - temp2) % MOD
        final.append(result)
        count = (count + 1) % len(key)

    for n in range(len(final)):
        temp = russianList[final[n]]
        final[n] = temp

    return final


def decrypt(message: list[str], key: str):
    final = []
    count = 0
    for index, symbol in enumerate(message):
        temp1 = russianList.index(symbol)
        temp2 = russianList.index(key[count])
        unresult = (temp1 - temp2) % MOD
        final.append(unresult)
        count = (count + 1) % len(key)

    for n in range(len(final)):
        temp = russianList[final[n]]
        final[n] = temp
    return final


print(encryptDecrypt(cryptMode == "E", startMessage, key))
