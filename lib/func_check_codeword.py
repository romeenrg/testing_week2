def check_codeword(word):
    if word == 'horse':
        return 'Correct! Come in.'
    elif word[0] == 'h' and word[-1] == 'e':
        return 'Close, but nope.'
    else:
        return 'WRONG!'