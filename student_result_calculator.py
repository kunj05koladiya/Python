"""Student Result Calculator
A simple CLI program to calculate total marks, percentage and grade.
"""

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

def main():
    print("---- Student Result Calculator ----")
    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects <= 0:
            raise ValueError("Number of subjects must be positive.")
    except ValueError as e:
        print("Invalid input:", e)
        return

    subjects = []
    for i in range(num_subjects):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i+1}: "))
                if mark < 0 or mark > 100:
                    raise ValueError("Marks should be between 0 and 100.")
                subjects.append(mark)
                break
            except ValueError as e:
                print("Invalid input:", e)

    total = sum(subjects)
    percentage = total / num_subjects
    grade = calculate_grade(percentage)

    print("\n---- Result ----")
    print(f"Total Marks: {total:.2f}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

if __name__ == '__main__':
    main()
