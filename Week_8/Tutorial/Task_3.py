def compare_words(word1, word2):

    char_count = {}
    for each_char in word1:
        each_char = each_char.lower()
        if each_char in char_count:
            char_count[each_char] += 1
        else:
            char_count[each_char] = 1

    char_count2 = {}
    for each_char in word2:
        each_char = each_char.lower()
        if each_char in char_count2:
            char_count2[each_char] += 1
        else:
            char_count2[each_char] = 1

    print(char_count)
    print(char_count2)

    if char_count == char_count2:
        return True
    else:
        return False

def main():
    word1 = input("Please enter the first word: ")
    word2 = input("Please enter the second word: ")

    if compare_words(word1, word2):
        print(f"{word1} and {word2} are anagrams.")
    else:
        print(f"{word1} and {word2} are not anagrams.")

main()
