# String reversing

def reverse_string(word):
    reverse = ""

    for i in word:
        reverse = i + reverse

    return reverse


word = input("Enter the word: ")
result = reverse_string(word)
print(result)