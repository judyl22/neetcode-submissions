class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        for r in range(len(nums)):
            window = [r - k + 1, r]
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            if q[0] < window[0]:
                q.popleft()
            if window[0] >= 0:
                res.append(nums[q[0]])
        return res
