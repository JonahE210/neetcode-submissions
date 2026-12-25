class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        ln = len(nums)
        for i in range (len(nums) - 1, -1, -1):
            if nums[i] == val: 
                ln -= 1
                nums.remove(nums[i])

        return ln