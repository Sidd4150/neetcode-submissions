class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapped = defaultdict(int)
        
        for n in nums:
            mapped[n] += 1
        tupled = mapped.items()
        heap = []
        for val,count in tupled:
            heapq.heappush(heap,(count,val))
            if len(heap) > k:
                heapq.heappop(heap)

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(heap)[1])
        return ans
        
               

        