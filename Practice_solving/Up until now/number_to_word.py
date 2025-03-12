def number_to_word(number):
    digit_to_word = ("zero","one","two","three","four")
    words = [digit_to_word[int(digit)] for digit in str(number)]
    return ' '.join(words)

number = 1234
print(number_to_word(number))