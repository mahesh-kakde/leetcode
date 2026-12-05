num1 = 16
num2 = 14

def sol(num):
    l = 1
    r = num

    while l <= r:
        m = (l + r) // 2
        sqr = m * m

        if sqr == num:
            return True
        elif sqr < num:
            l = m + 1
        else:
            r = m - 1

    return False

print(sol(num1)) # True
print(sol(num2)) # False