def newtonSqrt(n, howmany):
    approx = 0.5 * n
    for i in range(howmany):
        better_approx = 0.5 * (approx + n / approx)
        approx = better_approx
    return better_approx

print("Newton square root value is =", newtonSqrt(10, 3))
print("Newton square root value is =", newtonSqrt(10, 5))
print("Newton square root value is =", newtonSqrt(10, 10))
