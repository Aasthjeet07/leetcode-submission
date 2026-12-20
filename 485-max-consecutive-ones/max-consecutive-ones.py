class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = 0
        max_con = 0
        n = len(nums)
        for i in range(n):
            if nums[i] == 1:
                curr += 1
                max_con = max(curr, max_con)
            else:
                curr = 0
        return max_con




            

            
        