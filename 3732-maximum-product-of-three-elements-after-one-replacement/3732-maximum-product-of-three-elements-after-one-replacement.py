class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        first_two_pos=nums[0]*nums[1]
        first_two_neg=nums[-1]*nums[-2]
        pivot_points=nums[0]*nums[-1]
        
        first_two_pos=abs(first_two_pos)*10**5
        first_two_neg=abs(first_two_neg)*10**5
        pivot_points=abs(pivot_points)*10**5

        return max(first_two_pos,first_two_neg,pivot_points)