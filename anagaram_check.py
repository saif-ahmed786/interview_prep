word_1 = input('Enter First Word:')
word_2 = input('Enter Second Word:')
first_word_dict = {}
second_word_dict = {}

if len(word_1) == len(word_2):
    for ch in word_1:
        if ch in first_word_dict:
            first_word_dict[ch] += 1
        else:
            first_word_dict[ch] = 1

    for ch in word_2:
        if ch in second_word_dict:
            second_word_dict[ch] += 1
        else:
            second_word_dict[ch] = 1
            

    if first_word_dict == second_word_dict:
        print('Valid Anagram')
    else:
        print('Invalid Anagram')
else:
    print('Invalid Anagram')