
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        pre = [1] * n
        suf = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                pre[i] = pre[i-1] + 1

        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                suf[i] = suf[i+1] + 1

        ans = max(pre)

        for i in range(n):
            l = pre[i-1] if i > 0 else 0
            r = suf[i+1] if i < n-1 else 0

            # Extend only left or only right
            ans = max(ans, l + 1, r + 1)

            # Combine both sides
            if i > 0 and i < n-1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, l + 1 + r)

        return min(ans, n)
