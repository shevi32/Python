from logic import (
    get_long_words,
    multiply_non_triples,
    transform_numbers_to_dict,
    map_char_frequency
)

def main():
    # נתוני דוגמה לבדיקה
    words = ["apple", "cat", "banana", "dog", "python"]
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    sentence = "hello world"

    # פלט תרגיל 1
    print("תרגיל 1 (מילים ארוכות):", get_long_words(words))

    # פלט תרגיל 2
    print("תרגיל 2 (לא מתחלק ב-3 כפול 2):", multiply_non_triples(numbers))

    # פלט תרגיל 3
    print("תרגיל 3 (מילון מספרים):", transform_numbers_to_dict(numbers))

    # פלט תרגיל 4
    print("תרגיל 4 (שכיחות תווים):", map_char_frequency(sentence))

if __name__ == "__main__":
    main()