# Student Record Management System

import os

# Data storage (list of dictionaries)
students = []


def displayMenu():
    """Display the main menu to the user."""
    print("\n" + "=" * 30)
    print("Student Record Manager")
    print("=" * 30)
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Show Statistics")
    print("5. Save to File")
    print("6. Load from File")
    print("7. Exit")
    print("=" * 30)


def addStudent():
    """Add a new student record after validating input."""
    print("\n--- Add New Student ---")
    
    # Student ID
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    
    # Check for duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists. Use a different ID.")
            return
    
    # Name
    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    
    # Age
    try:
        age = int(input("Enter Age: "))
        if age <= 0 or age > 120:
            print("Invalid age. Please enter a value between 1 and 120.")
            return
    except ValueError:
        print("Invalid age. Please enter a number.")
        return
    
    # Marks
    try:
        marks = float(input("Enter Marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid marks. Please enter a number.")
        return
    
    # Add student record
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully.")


def displayStudents():
    """Display all student records in a structured format."""
    if not students:
        print("\nNo student records found.")
        return
    
    print("\n" + "=" * 60)
    print(f"{'ID':<10} {'Name':<15} {'Age':<5} {'Marks':<5}")
    print("=" * 60)
    for student in students:
        print(f"{student['id']:<10} {student['name']:<15} {student['age']:<5} {student['marks']:<5.2f}")
    print("=" * 60)


def searchStudent():
    """Search for a student by ID and display details."""
    if not students:
        print("\nNo student records found. Please add students first.")
        return
    
    student_id = input("\nEnter Student ID to search: ").strip()
    
    for student in students:
        if student["id"] == student_id:
            print("\n--- Student Found ---")
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Marks: {student['marks']:.2f}")
            return
    
    print(f"Student with ID '{student_id}' not found.")


def calculateStatistics():
    """Calculate and display highest, lowest, and average marks."""
    if not students:
        print("\nNo student records found. Cannot calculate statistics.")
        return
    
    marks_list = [s["marks"] for s in students]
    highest = max(marks_list)
    lowest = min(marks_list)
    average = sum(marks_list) / len(marks_list)
    
    print("\n--- Statistics ---")
    print(f"Highest marks: {highest:.2f}")
    print(f"Lowest marks: {lowest:.2f}")
    print(f"Average marks: {average:.2f}")


def saveToFile():
    """Save all student records to a text file."""
    if not students:
        print("\nNo student records to save.")
        return
    
    filename = input("Enter filename to save (e.g., students.txt): ").strip()
    if not filename:
        print("Invalid filename.")
        return
    
    try:
        with open(filename, 'w') as file:
            for student in students:
                file.write(f"{student['id']},{student['name']},{student['age']},{student['marks']}\n")
        print(f"Successfully saved {len(students)} records to '{filename}'.")
    except Exception as e:
        print(f"Error saving to file: {e}")


def loadFromFile():
    """Load student records from a text file and reconstruct data."""
    global students
    filename = input("Enter filename to load from (e.g., students.txt): ").strip()
    
    if not os.path.exists(filename):
        print(f"File '{filename}' does not exist.")
        return
    
    try:
        loaded_students = []
        with open(filename, 'r') as file:
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) != 4:
                    print(f"Warning: Line {line_num} has invalid format, skipping.")
                    continue
                
                student_id, name, age_str, marks_str = parts
                
                # Validate data
                try:
                    age = int(age_str)
                    marks = float(marks_str)
                    if age <= 0 or age > 120 or marks < 0 or marks > 100:
                        print(f"Warning: Line {line_num} contains invalid age or marks, skipping.")
                        continue
                except ValueError:
                    print(f"Warning: Line {line_num} contains non-numeric age or marks, skipping.")
                    continue
                
                loaded_students.append({
                    "id": student_id,
                    "name": name,
                    "age": age,
                    "marks": marks
                })
        
        if loaded_students:
            students = loaded_students
            print(f"Successfully loaded {len(students)} records from '{filename}'.")
        else:
            print("No valid records found in the file.")
            
    except Exception as e:
        print(f"Error loading from file: {e}")


def main():
    """Main program loop with menu-driven interface."""
    while True:
        displayMenu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            addStudent()
        elif choice == '2':
            displayStudents()
        elif choice == '3':
            searchStudent()
        elif choice == '4':
            calculateStatistics()
        elif choice == '5':
            saveToFile()
        elif choice == '6':
            loadFromFile()
        elif choice == '7':
            print("\nExiting program. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 7.")


# Run the program
if __name__ == "__main__":
    main()