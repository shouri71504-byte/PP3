def longest_unique_substring(s):
    current = ""
    longest = ""

    for char in s:
        if char in current:
            index = current.index(char)
            current = current[index + 1:]
        current += char
        
        if len(current) > len(longest):
            longest = current
    return longest, len(longest)
text = input("Enter a string: ")
substring, length = longest_unique_substring(text)
print("Longest substring:", substring)
print("Length:", length)
