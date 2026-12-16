s1, k1 = "ABAB", 2
s2, k2 = "AABABBA", 1

def sol(s, k):
    freq = {}
    left = 0
    max_count = 0
    ans = 0

    for right in range(len(s)):
        freq[s[right]] = freq.get(s[right], 0) + 1
        max_count = max(max_count, freq[s[right]])

        while (right - left + 1) - max_count > k:
            freq[s[left]] -= 1
            left += 1

        ans = max(ans, right - left + 1)

    return ans

print(sol(s1, k1)) # 4
print(sol(s2, k2)) # 4