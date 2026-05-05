def power(x, y):
    if y == 0:
        return 1
    if y % 2 == 0:
        return power(x, y // 2) * power(x, y // 2)
    return x * power(x, y - 1)

def order(x):
    n = 0
    while x != 0:
        n += 1
        x //= 10
    return n

def is_armstrong(x):
    n = order(x)
    sum = 0
    temp = x
    while temp != 0:
        digit = temp % 10
        sum += power(digit, n)
        temp //= 10
    return sum == x

x = 153
print(is_armstrong(x))

x = 1253
print(is_armstrong(x))
