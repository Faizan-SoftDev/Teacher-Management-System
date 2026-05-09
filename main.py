class Teacher:
    def __init__(self, name, dept, subject, salary):
        self.name = name
        self.dept = dept
        self.subject = subject  # Fix: Added subject assignment
        self.salary = salary

    def __str__(self):
        return f"Name: {self.name}, Dept: {self.dept}, Subject: {self.subject}, Salary: {self.salary}"

class Adminsystem:
    def __init__(self):
        self.teachers = [] 

    def add_teacher(self): # Fix: Renamed for consistency
        try:
            name = input("Enter the teacher name: ").strip()
            dept = input("Enter the dept of teacher: ").strip()
            subj = input("Enter subject name: ").strip()
            salary = input("Enter the salary: ").strip()
            
            teacher = Teacher(name, dept, subj, salary)
            self.teachers.append(teacher)
            print("\n✅ Teacher added successfully.")
        except Exception as e:
            print(f"Error: {e}")

    def view_teachers(self): # Fix: Consolidated view logic
        if not self.teachers:
            print("\n📭 No teachers found.")
        else:
            print("\n--- Teachers List ---")
            for idx, teacher in enumerate(self.teachers, start=1):
                print(f"{idx}. {teacher}")
            print("----------------------")

    def remove_teacher(self):
        if not self.teachers:
            print("\n⚠️ No teachers to remove.")
            return
        
        self.view_teachers()
        try:
            index = int(input("Enter number to remove teacher: "))
            if 1 <= index <= len(self.teachers):
                removed = self.teachers.pop(index - 1)
                print(f"\n🗑️ Teacher '{removed.name}' removed successfully!")
            else:
                print("❌ Invalid teacher number.")
        except ValueError:
            print("❌ Please enter a valid number.")

    def count_teachers(self): # Fix: Method name matched with main loop
        print(f"\n📊 Total teachers: {len(self.teachers)}")

# Main program loop
if __name__ == "__main__":
    system = Adminsystem()
    while True:
        print("\n--- Admin Dashboard ---")
        print("1. Add teacher")
        print("2. View all teachers")
        print("3. Remove teacher")
        print("4. Count total teachers")
        print("5. Exit")
        
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == "1":
            system.add_teacher()
        elif choice == "2":
            system.view_teachers()
        elif choice == "3":
            system.remove_teacher()
        elif choice == "4":
            system.count_teachers()
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice, please try again.")