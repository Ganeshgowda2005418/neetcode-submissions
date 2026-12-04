from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        
        n = len(s)
        m = len(p)
        
        # Frequency array for pattern 'p'
        freq_p = [0] * 26
        for char in p:
            freq_p[ord(char) - ord('a')] += 1
        
        # Frequency array for the current window in 's'
        current_freq = [0] * 26
        
        # --- Step 1: Fill the first window (indices 0 to m-1) ---
        for i in range(m):
            current_freq[ord(s[i]) - ord('a')] += 1
            
        # Check if the first window is an anagram
        result = []
        if all(current_freq[i] == freq_p[i] for i in range(26)):
            result.append(0)
            
        # --- Step 2: Slide the window across s ---
        # We start from index m (since we already processed 0 to m-1)
        for i in range(m, n):
            # Add the new character entering the window at s[i]
            current_freq[ord(s[i]) - ord('a')] += 1
            
            # Remove the old character leaving the window at s[i-m]
            current_freq[ord(s[i-m]) - ord('a')] -= 1
            
            # Check for match and record the correct starting index
            if all(current_freq[j] == freq_p[j] for j in range(26)):
                result.append(i - m + 1)
                
        return result

# --- Testing your specific case from the screenshot ---
s = "baca"
p = "ac"
solution = Solution()
print(solution.findAnagrams(s, p)) 
# This should print: [1, 2]
