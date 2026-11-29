class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # create an empty string to store our output
        # first condition is to check what happen if our word have a shorter strings than the other
        # second condition what would happen if our first couple of word doesnt matches 

        # 1. make an empty string res
        res = ""
        # 2. outer loop: goes through each letter position i of the first word
        for i in range(len(strs[0])):
            # 3. inner loop: check every word at that position. If that word has run out or that letter is differnt we would return res 
            for word in strs:
                # if <word has run out> or <letter is different>:
                if i == len(word) or word[i] != strs[0][i] :
                    return res
            # 4. Add the letters to res with +
            res += strs[0][i]
            # 5. After the loops, return res
        return res