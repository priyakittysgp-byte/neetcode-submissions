class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
                anag = {}
                for word in strs:
                 sorted_str = "".join(sorted(word))
                 if sorted_str in anag:
                      anag[sorted_str].append(word)
                 else:
                      anag[sorted_str] = [word]
                return list(anag.values() )