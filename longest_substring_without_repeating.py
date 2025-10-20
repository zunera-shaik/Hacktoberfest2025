def length_of_longest_substring(s):
    seen = {}
    start = max_length = 0
    for i, ch in enumerate(s):
        if ch in seen and seen[ch] >= start:
            start = seen[ch] + 1
        seen[ch] = i
        max_length = max(max_length, i - start + 1)
    return max_length

if __name__ == "__main__":
    s = "abcabcbb"
    print(length_of_longest_substring(s))
