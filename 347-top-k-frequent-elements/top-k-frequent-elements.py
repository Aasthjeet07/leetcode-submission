from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mpp = {}
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1
        
        freq = sorted(mpp.items(),key= lambda x:x[1],reverse=True)

        res = []

        for num, count in freq[:k]:
            res.append(num)

        return res

            
        