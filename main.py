import random


LETTER_SCORES = {
    'А': 1, 'Б': 3, 'В': 1, 'Г': 3, 'Д': 2, 'Е': 1, 'Ё': 3, 'Ж': 5, 'З': 5, 'И': 1,
    'Й': 4, 'К': 2, 'Л': 2, 'М': 2, 'Н': 1, 'О': 1, 'П': 2, 'Р': 1, 'С': 1, 'Т': 1,
    'У': 2, 'Ф': 10, 'Х': 5, 'Ц': 5, 'Ч': 5, 'Ш': 8, 'Щ': 10, 'Ъ': 10, 'Ы': 4, 'Ь': 3,
    'Э': 8, 'Ю': 8, 'Я': 3
}


def get_random_letter():
    all_keys = LETTER_SCORES.keys()
    converted_dictionary = list(all_keys)
    random_letter = random.choice(converted_dictionary)
    wrong_letter = ['Ъ', 'Ь', 'Ы']
    while random_letter in wrong_letter:
        random_letter = random.choice(converted_dictionary)
    return random_letter


def get_word_with_letter(letter):
    while True:
        word = input(f"Введите слово на букву {letter}: ")
        if word[0].upper() != letter:
            print(f"Слово должно начинаться с буквы {letter}. Попробуйте снова.")
        elif len(word) < 2:
            print(f"В слове должно быть минимум 2 буквы")
        else:
            return word


def calculate_score(word):
    all_scores = []
    for letter in word:
        scores = LETTER_SCORES.get(letter.upper(), 0)
        all_scores.append(scores)
    sum_scores = sum(all_scores)
    return sum_scores


def main():
    start_letter = get_random_letter()
    print("Начальная буква:", start_letter)
    print("Игрок 1")
    player_one_word = get_word_with_letter(start_letter)
    print("Игрок 2")
    player_two_word = get_word_with_letter(start_letter)
    score_one = calculate_score(player_one_word)
    score_two = calculate_score(player_two_word)
    print(f"Игрок 1 ввел слово {player_one_word} и набрал {score_one} очков")
    print(f"Игрок 2 ввел слово {player_two_word} и набрал {score_two} очков")
    if score_one > score_two:
        print("Игрок 1 победил!")
    elif score_one == score_two:
        print("Ничья!")
    else:
        print("Игрок 2 победил!")


if __name__ == '__main__':
    main()
