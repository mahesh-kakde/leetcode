nums1, k1 = [1,1,1,0,0,0,1,1,1,1,0], 2
nums2, k2 = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3

def sol(nums, k):
    left = 0
    zeros = 0
    ans = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1

        ans = max(ans, right - left + 1)

    return ans

print(sol(nums1, k1))
print(sol(nums2, k2))