startMessage = list(input("Введите ваше сообщение: ").replace(" ", "").lower())
englishList = list("abcdefghijklmnopqrstuvwxyz")
russianList = list("абвгдежзийклмнопрстуфхцчшщыьэюя")

sizeMessage = len(startMessage)


def checkAlph(arr: list[str]):
    for n in arr:
        if n in startMessage:
            return True
    return False


russianResult = checkAlph(russianList)
englishResult = checkAlph(englishList)
currentAlph = []

if russianResult and englishResult:
    tempList = russianList.copy()
    for n in englishList:
        tempList.append(n)
    currentAlph = tempList.copy()
elif russianResult:
    currentAlph = russianList.copy()
elif englishResult:
    currentAlph = englishList.copy()

# print("Номер по частоте употребления | Буква | Частотность | Частоность %")
# headerList = ["Номер по частоте употребления", "Буква", "Частотность", "Частотность %"]
formatRow = "{:<30} | {:<5} | {:<15} | {:<5}"
print(
    formatRow.format(
        "Номер по частоте употребления", "Буква", "Частотность", "Частотность %"
    )
)
DictionaryResult = {}
for index, symbol in enumerate(currentAlph):
    countSymbol = startMessage.count(symbol)
    percentage = (countSymbol / sizeMessage) * 100
    DictionaryResult[symbol] = [countSymbol, percentage]
    # print(formatRow.format(index, symbol, countSymbol, percentage))
DictionaryResult = dict(
    sorted(DictionaryResult.items(), key=lambda item: item[1][0], reverse=True)
)

count = 1
for index, item in DictionaryResult.items():
    print(formatRow.format(count, index, item[0], item[1]))
    count += 1
