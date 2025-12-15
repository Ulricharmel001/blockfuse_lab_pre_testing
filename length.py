def length_of_longest_substring(s):
    longest = 0
    start = 0
    seen = {}

    for i, char in enumerate(s):
        if char in seen and seen[char] >= start:
            start = seen[char] + 1  
        seen[char] = i
        longest = max(longest, i - start + 1)

    return longest





print(length_of_longest_substring("abcabcbb"))  
print(length_of_longest_substring("bbbbb"))    
print(length_of_longest_substring("pwwkew"))  
print(length_of_longest_substring("abcdef"))    

