class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
            
        l = 0
        r = len(s1) - 1
        freq1 = {}
        for c in s1: 
            freq1[c] = freq1.get(c, 0) + 1

        freq2 = {}
        for c in range(r + 1): 
            freq2[s2[c]] = freq2.get(s2[c], 0) + 1
        
        while r < len(s2)-1: 
            if freq1 == freq2:
                return True 
            else: 
                freq2[s2[l]] -= 1
                if freq2[s2[l]] == 0:
                    del freq2[s2[l]]

                l += 1
                r += 1
                freq2[s2[r]] = freq2.get(s2[r], 0) + 1
        
        if freq1 == freq2:
            return True

        return False
            


                                                                                                                                                                                                                     