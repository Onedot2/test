# textx contract
## part 1: textx/word_count.py
tests: tests/test_word_count.py: test_word_count_basic, test_word_count_empty, test_word_count_spaces
exports: word_count
## part 2: textx/char_count.py
tests: tests/test_char_count.py: test_char_count_basic, test_char_count_empty, test_char_count_spaces
exports: char_count
## part 3: textx/reverse_words.py
tests: tests/test_reverse_words.py: test_reverse_words_basic, test_reverse_words_single, test_reverse_words_empty
exports: reverse_words
## part 4: textx/capitalize_words.py
tests: tests/test_capitalize_words.py: test_capitalize_words_basic, test_capitalize_words_mixed, test_capitalize_words_empty
exports: capitalize_words
## part 5: textx/is_palindrome.py
tests: tests/test_is_palindrome.py: test_is_palindrome_true, test_is_palindrome_false, test_is_palindrome_case_and_spaces
exports: is_palindrome
