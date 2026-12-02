def count_vowels(s):
    count = 0
    vowel = "aeiouAEIOU"
    for ch in s:
        if ch in vowel:
            count += 1
    print(count)
count_vowels("hello")