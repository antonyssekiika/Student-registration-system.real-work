class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | Grade: {self.grade}"

class RegistrationSystem:
    def __init__(self, school_name, motto, badge_icon):
        self.school_name = school_name
        self.motto = motto
        self.badge_icon = badge_icon
        self.students = {}

    def display_header(self):
        print(f"\n{'='*40}")
        print(f"{self.badge_icon} {self.school_name.upper()} {self.badge_icon}")
        print(f"'{self.motto}'")
        print(f"{'='*40}")

    def add_student(self):
        sid = input("Enter Student ID: ")
        if sid in self.students:
            print("❌ Error: Student ID already exists.")
            return
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        grade = input("Enter Grade: ")
        self.students[sid] = Student(sid, name, age, grade)
        print(f"✅ Student {name} added successfully!")

    def remove_student(self):
        sid = input("Enter Student ID to remove: ")
        if self.students.pop(sid, None):
            print(f"🗑️ Student {sid} removed.")
        else:
            print("❌ Error: Student ID not found.")

    def update_student(self):
        sid = input("Enter Student ID to update: ")
        if sid in self.students:
            print("Enter new details (leave blank to keep current):")
            name = input(f"New Name [{self.students[sid].name}]: ") or self.students[sid].name
            age = input(f"New Age [{self.students[sid].age}]: ") or self.students[sid].age
            grade = input(f"New Grade [{self.students[sid].grade}]: ") or self.students[sid].grade
            self.students[sid] = Student(sid, name, age, grade)
            print("📝 Student information updated!")
        else:
            print("❌ Error: Student ID not found.")

    def list_students(self):
        if not self.students:
            print("📭 No students registered yet.")
        else:
            print("\n--- Registered Students ---")
            for s in self.students.values():
                print(s)

def main():
    print("--- System Setup ---")
    name = input("School Name: ")
    motto = input("School Motto: ")
    badge = input("School Badge (Emoji or Symbol): ")
    
    system = RegistrationSystem(name, motto, badge)

    while True:
        system.display_header()
        print("1. Add Student\n2. Remove Student\n3. Update Student\n4. List All Students\n5. Exit")
        choice = input("\nSelect an option: ")

        if choice == '1': system.add_student()
        elif choice == '2': system.remove_student()
        elif choice == '3': system.update_student()
        elif choice == '4': system.list_students()
        elif choice == '5': break
        else: print("Invalid choice, try again.")

if __name__ == "__main__":
    main()