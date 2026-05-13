def analyze_list(lst):
    """
    ניתוח רשימת מספרים: החזרת סט ייחודי, ממוצע, מינימום ומקסימום.
    """
    if not lst:
        return None

    analysis = {
        "unique_numbers": set(lst),
        "average": sum(lst) / len(lst),
        "minimum": min(lst),
        "maximum": max(lst)
    }
    return analysis


def filter_dict(d, threshold):
    """
    סינון מילון עובדים לפי סף שכר.
    """
    return [name for name, salary in d.items() if salary > threshold]