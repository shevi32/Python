from logic import inventory_summary, print_args_kwargs, find_student

def main():
    # בדיקת תרגיל 1
    inventory = {
        "Product A": (10, 50.5), # כמות: 10, מחיר: 50.5
        "Product B": (5, 100),   # כמות: 5, מחיר: 100
        "Product C": (20, 15.5)  # כמות: 20, מחיר: 15.5
    }
    print(f"Total inventory value: {inventory_summary(inventory)}")
    print("-" * 30)

    # בדיקת תרגיל 2
    print("Testing print_args_kwargs:")
    print_args_kwargs(10, 20, "Hello", user="Admin", status="Active")
    print("-" * 30)

    # בדיקת תרגיל 3
    students_data = {
        "101": {"name": "Israel", "grade": 95},
        "102": {"name": "Abraham", "grade": 88}
    }
    print("Searching for ID 101:", find_student(students_data, "101"))
    print("Searching for ID 999:", find_student(students_data, "999"))

if __name__ == "__main__":
    main()