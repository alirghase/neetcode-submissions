class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = {}
        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word in group_anagrams:
                group_anagrams[sorted_word].append(word)
            else:
                group_anagrams[sorted_word] = [word]
        return list(group_anagrams.values())