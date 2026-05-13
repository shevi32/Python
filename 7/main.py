from logic import calculate_area, calculate_perimeter
import data


def main():
    print(f"Welcome to {data.PROJECT_NAME}")

    # שימוש בנתונים מקובץ data ובפונקציות מקובץ logic
    area = calculate_area(data.DEFAULT_WIDTH, data.DEFAULT_HEIGHT)
    perimeter = calculate_perimeter(data.DEFAULT_WIDTH, data.DEFAULT_HEIGHT)

    print(f"Width: {data.DEFAULT_WIDTH}, Height: {data.DEFAULT_HEIGHT}")
    print(f"Area: {area}")
    print(f"Perimeter: {perimeter}")


if __name__ == "__main__":
    main()