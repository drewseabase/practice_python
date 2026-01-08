def count_vowels(text):
    lower = text.lower()
    vowels_count = 0
    vowels = ['a', 'e', 'i', 'o', 'u']
    for i in text:
        if i in vowels:
            vowels_count += 1
    text = vowels_count
    return text

text = input("enter a string ")
result = count_vowels(text)
print(result)



