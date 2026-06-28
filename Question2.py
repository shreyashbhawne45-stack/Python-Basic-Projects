def analyze_string(s):
    # Check if the string is empty
    if len(s) == 0:
        print("The string is empty!")
        return

    # Print length
    print("Length of string:", len(s))

    # Print reversed string
    print("Reversed string:", s[::-1])

    # Count vowels
    vowels = "aeiouAEIOU"
    vowel_count = 0
    for char in s:
        if char in vowels:
            vowel_count = vowel_count + 1
    print("Number of vowels:", vowel_count)

    # Print characters with positive and negative indices
    print("\nCharacter Indexing:")
    length = len(s)
    for i in range(length):
        pos_index = i
        neg_index = i - length
        print("Character:", s[i], "| Positive Index:", pos_index, "| Negative Index:", neg_index)

# Get input from user
user_input = input("Enter a string: ")
analyze_string(user_input)