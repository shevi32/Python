def inventory_summary(inventory_dict):
    """
    תרגיל 1: חישוב הערך הכולל של המלאי (כמות כפול מחיר).
    """
    total_value = sum(quantity * price for quantity, price in inventory_dict.values())
    return total_value


def print_args_kwargs(*args, **kwargs):
    """
    תרגיל 2: הדפסת ארגומנטים מסוג args ו-kwargs.
    """
    print("Values of args:")
    for arg in args:
        print(arg)

    print("\nKeys and values of kwargs:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")


def find_student(students_dict, key):
    """
    תרגיל 3: חיפוש תלמיד במילון לפי מפתח.
    """
    # שימוש בשיטת get מאפשר להחזיר הודעה אם המפתח לא קיים
    student = students_dict.get(key)
    if student:
        return student
    return "שגיאה: התלמיד לא נמצא במערכת."