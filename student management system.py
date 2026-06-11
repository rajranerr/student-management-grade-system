class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self. grades = {} # Format: {'Subject': grade_float}

    def add_grade(self, subject, grade):
        if 0 <= grade <= 100:
            self.grades[subject] = grade
            return True
        return False
    
    def calculate_average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)
    
    def get_gpa_letter(self):
        avg = self.calculate_average()
        if avg >= 75: return 'A'
        elif avg >= 65: return 'B'
        elif avg >= 55: return 'C'
        elif avg >= 45: return 'D'
        else: return 'F'

class GradeManagementSystem:
    def __init__(self):
        self.students = {} # Format: {Student_id: Student_object}

    def add_student(self, student_id, name):
        if student_id in self.students:
            print(f"❌ student with ID {student_id} already exists.")
            return
        self.students[student_id] = Student(student_id, name)
        print(f"✅ Student '{name}' added successfully.")

    def record_grade(self, student_id, subject, grade):
        student = self.students.get(student_id)
        if not student:
            print("❌ Student not found.")
            return
        if student.add_grade(subject, grade):
            print(f"✅ Grade {grade} added to {subject} for {student.name}.")
        else:
            print("❌ Invalid grade! Please enter a value between 0 and 100.")

    def display_student_report(self, student_id):
        student = self.students.get(student_id)
        if not student:
            print("❌ Student not found.")
            return
        print(f"\n--- Report Card for {student.name} (ID: {student_id}) ---")
        if not student.grades:
            print("No grades recorded yet.")
            return
        for subject, grade in student.grades.items():
            print(f" * {subject}: {grade}")
        avg = student.calculate_average()
        print(f"Average Mark: {avg:.2f} | Final Grade: {student.get_gpa_letter()}")

    def display_all_students(self):
        if not self.students:
            print("❌ No student records available.")
            return
        print("\n================ All Student Records ================")
        for s_id, student in self.students.items():
            avg = student.calculate_average()
            print(f"ID: {s_id} | Name: {student.name} | Average: {avg:.2f} | Grade: {student.get_gpa_letter()}")


def main():
    system = GradeManagementSystem()
    
    while True:
        print("\n--- STUDENT GRADE MANAGEMENT SYSTEM ---")
        print("1. Add New Student")
        print("2. Record Subject Grade")
        print("3. View Individual Student Report")
        print("4. View All Student Summaries")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            s_id = input("Enter unique Student ID: ").strip()
            name = input("Enter Student Name: ").strip()
            if s_id and name:
                system.add_student(s_id, name)
            else:
                print("❌ Fields cannot be empty.")
                
        elif choice == '2':
            s_id = input("Enter Student ID: ").strip()
            subject = input("Enter Subject Name: ").strip()
            try:
                grade = float(input("Enter Grade (0-100): "))
                system.record_grade(s_id, subject, grade)
            except ValueError:
                print("❌ Invalid numeric input for grade.")
                
        elif choice == '3':
            s_id = input("Enter Student ID: ").strip()
            system.display_student_report(s_id)
            
        elif choice == '4':
            system.display_all_students()
            
        elif choice == '5':
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("❌ Invalid selection. Please choose a number from 1 to 5.")

if __name__ == '__main__':
    main()