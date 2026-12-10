class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c=Counter(nums)
        d=sorted(c,key=c.get,reverse=True)
        return d[:k]