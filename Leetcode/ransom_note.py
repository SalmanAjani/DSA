"""
383. Ransom Note

Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
Each letter in magazine can only be used once in ransomNote.

Complexity:
- Time: O(M+N)
- Space: O(M+N)

Another Solution:
def construct_note(message, letters):
    lookup = {}

    for letter in message:
        lookup[letter] = lookup.get(letter, 0) + 1

    for letter in letters:
        if lookup.get(letter, 0) > 0:
            lookup[letter] -= 1

    for letter in lookup:
        if lookup[letter] > 0:
            return False

    return True
"""


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        required = {}
        available = {}

        for letter in ransomNote:
            required[letter] = required.get(letter, 0) + 1

        for letter in magazine:
            available[letter] = available.get(letter, 0) + 1

        for letter in required:
            if not available.get(letter) or available[letter] < required[letter]:
                return False

        return True
