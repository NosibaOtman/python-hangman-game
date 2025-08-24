import hangman_helper as hp


def update_word_pattern(word, pattern, letter):
    lst1 = list(pattern)
    for i in range(len(word)):
        if letter in word[i]:
            lst1[i] = letter
    return ''.join(lst1)


def check_the_letter(letter):
    if len(letter) != 1 or letter != letter.lower() or not letter.isalpha():
        return False
    return True


def run_single_game(word_list, score):
    word1 = hp.get_random_word(word_list)
    wrong_lst = []
    pattern = "_" * len(word1)
    msg = "Let's start Hangman!"
    while score > 0 and pattern != word1:
        hp.display_state(pattern, wrong_lst, score, msg)
        k, m = hp.get_input()
        if k == hp.LETTER:
            if not check_the_letter(m):
                continue
            if m in pattern:
                msg = "This is already in pattern please chose a new letter"
            elif m in word1:
                score -= 1
                pattern = update_word_pattern(word1, pattern, m)
                x = word1.count(m)
                score = score + (x * (x + 1)) // 2
            else:

                msg = "it is a wrong guess"
                if m not in wrong_lst:
                    score -= 1
                    wrong_lst.append(m)
        elif k == hp.WORD:
            score = score - 1
            if m == word1:
                y = pattern.count("_")
                score += y * (y + 1) // 2
                pattern = word1
                break
        else:
            score -= 1
            filter_lst = filter_words_list(word_list, pattern, wrong_lst)
            n = len(filter_lst)
            if n > hp.HINT_LENGTH:
                lst = []
                for i in range(hp.HINT_LENGTH):
                    lst.append(filter_lst[(n * i) // hp.HINT_LENGTH])
                filter_lst = lst
            hp.show_suggestions(filter_lst)
    if pattern == word1:
        msg = "You win! The word is " + word1
    else:
        msg = "Oops You lost! the word is" + word1
    hp.display_state(pattern, wrong_lst, score, msg)
    return score


def main():
    word_list = hp.load_words("words.txt")
    score = hp.POINTS_INITIAL
    num_of_games = 1
    while True:
        score = run_single_game(word_list, score)
        s = str(score)
        g = str(num_of_games)
        msg = ". Do you want to play again?"
        play = hp.play_again("You played " + g + ", your score is " + s + msg)
        if play is False:
            break
        num_of_games += 1
        if score == 0:
            num_of_games = 1
            score = hp.POINTS_INITIAL


def filter_words_list(words, pattern, wrong_guess_lst):
    filter_list = []
    for word in words:
        flag = True
        if len(word) == len(pattern):
            for letter in wrong_guess_lst:
                if letter in word:
                    flag = False
            for i in range(len(word)):
                if pattern[i] != "_":
                    if word[i] != pattern[i] or pattern.count(
                            word[i]) != word.count(word[i]):
                        flag = False
        else:
            continue
        if flag is True:
            filter_list.append(word)
    return filter_list


# def check_the_letter_in_pattern(word, pattern, letter):
#     a = word.count(letter)
#     b = pattern.count(letter)
#     for i in range(len(word)):
#         if letter(i) in pattern(i) and a == b:
#             return True
#     return False
#
#
# def check_letter_in_wrong_guess_lst(letter, wrong_guess_lst):
#     if letter in wrong_guess_lst():
#         return False
#     return True
#
if __name__ == '__main__':
    main()
