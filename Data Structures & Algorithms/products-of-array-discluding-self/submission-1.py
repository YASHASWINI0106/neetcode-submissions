class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        l=[1]*n
        r=[1]*n
        ans=[1]*n

        left=1
        for i in range(n):
            l[i]=left
            left=left*nums[i]

            right =1

        for i in range(n-1,-1,-1):
            
                r[i]=right
                right=right*nums[i]

        for i in range(n):
                    ans[i]=l[i]*r[i]

        return ans

        