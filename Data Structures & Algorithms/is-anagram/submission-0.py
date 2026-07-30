class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map = dict()
        for letter in s:
            hash_map[letter] = hash_map.get(letter, 0) + 1
        
        print(hash_map)
        for letter in t:
            hash_map[letter] = hash_map.get(letter, 0) - 1
            if hash_map[letter] == 0:
                hash_map.pop(letter)
        
        print(hash_map)
        if hash_map:
            return False
        else:
            return True
        