num = int(input("Write a number:"))


def sign(number: int):
    return 0 if number == 0 else number / abs(number)


print(sign(num))
