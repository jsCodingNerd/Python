def number_to_words(number):
    digit_words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    words = [digit_words[int(digit)] for digit in str(number)]
    return ' '.join(words)

number = 1234
print(f"The number {number} in words is: {number_to_words(number)}")