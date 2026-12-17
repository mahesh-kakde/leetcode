s1_1, s1_2 = "ab", "eidbaooo"
s2_1, s2_2 = "ab", "eidboaoo"

from collections import Counter
def sol(s1, s2):
    if len(s1) > len(s2):
        return False

    freq1 = Counter(s1)
    freq2 = Counter(s2[:len(s1)])

    if freq1 == freq2:
        return True

    left = 0

    for right in range(len(s1), len(s2)):
        freq2[s2[right]] += 1
        freq2[s2[left]] -= 1

        if freq2[s2[left]] == 0:
            del freq2[s2[left]]

        left += 1

        if freq1 == freq2:
            return True

    return False

print(sol(s1_1, s1_2)) # True
print(sol(s2_1, s2_2)) # False