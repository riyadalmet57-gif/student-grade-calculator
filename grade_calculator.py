# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent Work! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up 👍"
    elif marks >= 70:
        return "C", "Good Job 🙂"
    elif marks >= 60:
        return "D", "You can do better 💪"
    else:
        return "F", "Don't give up! Try again 🔥"


# Main program
while True:
    name = input("Enter student name: ")
    
    try:
        marks = int(input("Enter marks (0-100): "))
        
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            continue
        
        grade, message = calculate_grade(marks)
        
        print("\nRESULT FOR", name.upper())
        print("Marks:", marks, "/100")
        print("Grade:", grade)
        print("Message:", message)
        break
    
    except ValueError:
        print("Please enter valid number!")