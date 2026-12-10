piles1, h1 = [3,6,7,11], 8
piles2, h2 = [30,11,23,4,20], 5
piles3, h3 = [30,11,23,4,20], 6

from math import ceil
def sol(piles, h):
    l = 1
    r = max(piles)

    while l < r:
        m = (l + r) // 2
        hours = 0

        for pile in piles:
            hours += ceil(pile / m)

        if hours <= h:
            r = m
        else:
            l = m + 1

    return l

print(sol(piles1, h1)) # 4
print(sol(piles2, h2)) # 30
print(sol(piles3, h3)) # 23