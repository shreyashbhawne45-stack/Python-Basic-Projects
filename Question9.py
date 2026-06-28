import math

sentence = input("Enter a sentence: ")

# Split sentence into plain words
words = sentence.split()

# Remove duplicates using set
unique_words = set(words)

# Sort them alphabetically
sorted_words = sorted(unique_words)
print("Unique words in alphabetical order:", sorted_words)

# Math module operation
count = len(sorted_words)
power_result = math.pow(count, 2)
print("Total unique words raised to power 2:", power_result)