# 1. Funny String
def funnyString(s):
    r = s[::-1]
    for i in range(1, len(s)):
        if abs(ord(s[i]) - ord(s[i-1])) != abs(ord(r[i]) - ord(r[i-1])):
            return "Not Funny"
    return "Funny"

# 2. Alternating Characters
def alternatingCharacters(s):
    deletions = 0
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            deletions += 1
    return deletions

# 3. Caesar Cipher 1
def caesarCipher(s, k):
    result = []
    for char in s:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + k) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

# 4. Grid Challenge
def gridChallenge(grid):
    sorted_grid = [sorted(row) for row in grid]
    for col in range(len(sorted_grid[0])):
        for row in range(1, len(sorted_grid)):
            if sorted_grid[row][col] < sorted_grid[row-1][col]:
                return "NO"
    return "YES"

# 5. Two Characters
def alternate(s):
    import itertools
    chars = set(s)
    max_len = 0
    for c1, c2 in itertools.combinations(chars, 2):
        filtered = [c for c in s if c == c1 or c == c2]
        valid = True
        for i in range(1, len(filtered)):
            if filtered[i] == filtered[i-1]:
                valid = False
                break
        if valid and len(filtered) > max_len:
            max_len = len(filtered)
    return max_len