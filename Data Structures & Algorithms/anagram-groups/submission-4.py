class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = {}
        for word in strs:
            word_sorted = ''.join(sorted(word))
            if word_sorted in group_anagrams:
                group_anagrams[word_sorted].append(word)
            else:
                group_anagrams[word_sorted] = [word]
        
        return list(group_anagrams.values())