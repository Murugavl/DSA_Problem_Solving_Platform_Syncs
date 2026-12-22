from collections import Counter


class Solution:

    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each character in s
        freq = Counter(s)

        # If we already have at most k distinct characters, no deletions are needed
        if len(freq) <= k:
            return 0

        # Sort the frequencies in ascending order
        sorted_freqs = sorted(freq.values())

        # Delete all occurrences of the (len(freq) - k) least frequent characters
        deletions_needed = len(freq) - k
        return sum(sorted_freqs[:deletions_needed])
