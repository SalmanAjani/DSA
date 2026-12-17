"""
1941. Check if All Characters Have Equal Number of Occurrences
Given a string s, return true if s is a good string, or false otherwise.
A string s is good if all the characters that appear in s have the same number of occurrences (i.e., the same frequency).

Solution TC & Space:
Time complexity: O(n)
Space complexity: O(k), where k is the number of unique characters.
"""


class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        lookup = {}

        for letter in s:
            lookup[letter] = lookup.get(letter, 0) + 1

        firstFreq = next(iter(lookup.values()))

        for letter in lookup:
            if lookup[letter] != firstFreq:
                return False

        return True
