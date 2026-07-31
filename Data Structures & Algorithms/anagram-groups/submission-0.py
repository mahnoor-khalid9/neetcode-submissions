class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        dict_anagrams = dict()
        for string in strs:
            sorted_str = "".join(sorted(string))

            if sorted_str not in dict_anagrams:
                dict_anagrams[sorted_str] = [string]
            else:
                dict_anagrams[sorted_str].append(string)

        return list(dict_anagrams.values())