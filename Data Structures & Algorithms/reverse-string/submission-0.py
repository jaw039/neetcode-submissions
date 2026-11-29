class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # 1. set up the pointers (left & right)
        left = 0
        right = len(s) - 1

        # 2. iterate through the array of characters 
        ## we know when to stop when left pointer is bigger than the right pointer
        while left < right:
        # create temp variable to store the left pointers
            temp = s[right]
        # swap the left pointer to the right pointer
            s[right] = s[left]
        # the right pointer than will call left pointer
            s[left] = temp
        # after this loop is done add 1 to left pointer, -1 on the right pointer
            left += 1
            right -= 1 