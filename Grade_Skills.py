def calculate_average(marks):
    return sum(marks) / len(marks)


def assign_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F (Fail)"


def main():
    name = input("Enter student name: ")
    n = int(input("Enter number of subjects: "))

    marks = []
    for i in range(1, n + 1):
        while True:
            m = float(input(f"Enter marks for subject {i} (0-100): "))
            if 0 <= m <= 100:
                marks.append(m)
                break
            print("Marks must be between 0 and 100. Try again.")

    average = calculate_average(marks)
    grade = assign_grade(average)

    print("\n--- Result ---")
    print(f"Student : {name}")
    print(f"Total   : {sum(marks)}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")


if __name__ == "__main__":
    main()
