# Create a function that counts vowels in a string.

# Example:
# Enter a word: python
# Number of vowels: 1


# Requirements:
# 1. Function name: count_vowels()
# 2. One parameter.
# 3. Use a loop.
# 4. Use return.


def count_vowels(word):
    count = 0
    for i in word:
        if i in "aeiou":
            count += 1
        
    return count

word = input("Enter the number:")
NC = count_vowels(word)
print(NC)
