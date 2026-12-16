"""
242. Valid Anagram
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

def isAnagram(self, s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counter1 = {}
    counter2 = {}

    for letter in s:
        counter1[letter] = counter1.get(letter, 0) + 1

    for letter in t:
        counter2[letter] = counter2.get(letter, 0) + 1

    for key in counter1:
        if key not in counter2:
            return False
        if counter2[key] != counter1[key]:
            return False

    return True

For both solutions:
Time Complexity: O(n), where n is the length of the strings.
Space Complexity: O(k)
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        lookup = {}

        for letter in s:
            lookup[letter] = lookup.get(letter, 0) + 1

        for letter in t:
            if not lookup.get(letter):
                return False
            lookup[letter] -= 1

        return True
