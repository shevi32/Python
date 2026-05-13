from logic import analyze_list, filter_dict

def main():
    # בדיקת תרגיל 1: ניתוח רשימה
    test_numbers = [10, 20, 30, 20, 10, 50]
    list_results = analyze_list(test_numbers)
    print("--- ניתוח רשימת מספרים ---")
    print(list_results)

    # בדיקת תרגיל 2: סינון עובדים
    employees = {
        "Yossi": 8500,
        "Sara": 12000,
        "Levi": 9500,
        "Rivka": 15000
    }
    threshold_value = 10000
    high_earners = filter_dict(employees, threshold_value)
    print("\n--- עובדים עם שכר מעל 10,000 ---")
    print(high_earners)

if __name__ == "__main__":
    main()