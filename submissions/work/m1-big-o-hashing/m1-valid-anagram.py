def is_anagram(s, t):
    count = {}

    for char in s:
        count[char] = count.get(char, 0) + 1

    for char in t:
        if char not in count:
            return False
        count[char] -= 1

        if count[char] < 0:
            return False

    return all(value == 0 for value in count.values())


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))