class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        charFrequencies = {}

        for s in s1: 
            charFrequencies[s] = charFrequencies.get(s, 0) + 1
        
        tmp = charFrequencies
        for s in s2: 
            if tmp.get(s, -1) >= 0:
                tmp[s] = tmp[s] - 1
                if tmp[s] == 0:
                    done = False
                    for c in tmp:
                        if tmp[c] == 0:
                            done = True
                        else:
                            done = False
                            break
                    if done == True:
                        return done
            else: 
                tmp = charFrequencies
        return False 
            


                                                                                                                                                                                                                     