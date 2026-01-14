# Шифр цезаря

ABC = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

abc_list = []

for n in range(len(ABC)):
    abc_list.append(ABC[n])

size = len(abc_list)


def decompile(step: int, current_list: list[str]):
    result_list = current_list.copy()

    for n in range(len(result_list)):
        char = result_list[n]

        if char in abc_list:
            f = abc_list.index(char)
            new_index = (f - step) % size
            result_list[n] = abc_list[new_index]

    # for n in range(len(current_list)):
    #     for f in range(size):
    #         if current_list[n] == abc_list[f]:
    #             try:
    #                 result_list[n] = abc_list[f - step]
    #             except IndexError:
    #                 result_list[n] = abc_list[size - step]

    print(f"R{step}: ", "".join(result_list))


def procherk():
    for n in range(60):
        print("-", end="")
    print()


print("Шифр цезаря")
procherk()

answer_string = input("Enter your sentence: ").lower()

for n in range(len(ABC)):
    decompile(n, list(answer_string))
