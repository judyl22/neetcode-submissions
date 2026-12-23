class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap = []
        for i in range(k - 1):
            heapq.heappush(max_heap, (-nums[i], i))
        res = []
        for i in range(len(nums) - k + 1):
            window = [i, i + k - 1]
            heapq.heappush(max_heap, (-nums[window[1]], window[1]))
            num, index = max_heap[0]
            num = -num
            while index < window[0]:
                heapq.heappop(max_heap)
                num, index = max_heap[0]
                num = -num
            res.append(num)
        return res
