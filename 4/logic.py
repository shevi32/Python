def get_long_words(word_list):
    # תרגיל 1: סינון מילים שאורכן גדול מ-3
    return [word for word in word_list if len(word) > 3]

def multiply_non_triples(num_list):
    # תרגיל 2: החזרת מספרים שאינם מתחלקים ב-3 כשהם מוכפלים ב-2
    return [num * 2 for num in num_list if num % 3 != 0]

def transform_numbers_to_dict(num_list):
    # תרגיל 3: יצירת מילון - מפתח הוא המספר, ערך הוא כפול 2 אם זוגי, אחרת None
    return {num: (num * 2 if num % 2 == 0 else None) for num in num_list}

def map_char_frequency(text):
    # תרגיל 4: מילון שבו המפתחות הם התווים והערכים הם מספר המופעים שלהם
    return {char: text.count(char) for char in text}