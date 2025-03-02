# Function to calculate average marks
def calculate_percentage(marks):
    return sum(marks) / len(marks)

# Function to determine grade based on percentage
def determine_grade(percentage):
    if percentage > 90:
        return "A"
    elif percentage > 80:
        return "B"
    elif percentage > 70:
        return "C"
    elif percentage > 40:
        return "D"
    else:
        return "F"

# Main program
def main():
    print("Enter marks for 5 subjects:")
    marks = []  # To store marks of the subjects
    for i in range(1, 6):  # Loop to take input for 5 subjects
        mark = float(input(f"Subject {i}: "))
        marks.append(mark)

    percentage = calculate_percentage(marks)
    grade = determine_grade(percentage)

    print(f"\nYour percentage: {percentage:.2f}%")
    print(f"Your grade: {grade}")

# Run the program
if __name__ == "__main__":
    main()
