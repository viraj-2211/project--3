
print(*50 * "*")
print("Welcome to the Student Data Organizer")
print(*50 * "*")

students = [
    {"id": 101, 
    "name": "Ankit",
    "age": 16,
    "subject": "python", 
    "marks": 75, 
    "grade": "A",
     "birthday": "2007-11-26" },

    {"id": 102, 
    "name": "Aman", 
    "age": 17,
    "subject": "python", 
    "marks": 85,
    "grade": "B",
     "birthday": "2000-02-01"}, 
    
    {"id": 103, 
    "name": "Viraj", 
    "age": 18,
    "subject": "python", 
    "marks": 80,
    "grade": "B",
     "birthday": "2004-03-01"},

    {"id": 104, 
    "name": "Ethen", 
    "age": 22,
    "subject": "python", 
    "marks": 81,
    "grade": "A",
     "birthday": "2005-04-01"},

    {"id": 105, 
    "name": "Alice", 
    "age": 19,
    "subject": "python", 
    "marks": 90,
    "grade": "A",
     "birthday": "2003-05-01"},
]
Student_data = {}


while True:
    print("select an option:")  
    print("1. Add a new student record")
    print("2. View all student records")
    print("3. Update student information")
    print("4. Delete a student's record")
    print("5. Display subjects offered")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        
        id =int(input("Enter student ID: "))
        for s in students:
            if s['id'] != id:
                print(f"Student with ID {id} already exists.")
                break
        else:
            print("Adding student...")
            name = input("Enter student name: ")
            subject = input("Enter student subject: ")
            grade = input("Enter student grade: ")
            birthday =input("Enter student birthday (YYYY-MM-DD): ")
            age = int(input("Enter student age: "))
            
            immutable_things=(id,birthday)
            students_info={"immutable_things": immutable_things, "name": name, "subject": subject, "grade": grade, "birthday": birthday, "age": age}
            students.append(students_info)
            print("Student record added successfully!")
        
    elif choice == '2':
        print("\nStudent Records:")
        for s in students:
            print(f"ID: {s['id']}, Name: {s['name']}, Subject: {s['subject']}, Grade: {s['grade']}, Birthday: {s['birthday']}, Age: {s['age']}")

    elif choice == '3':
        id = int(input("Enter student ID to update: "))
        for s in students:
            if s['id'] == id:
                name = input("Enter new student name: ")
                subject = input("Enter new student subject: ")
                marks = int(input("Enter new student marks: "))
                grade = input("Enter new student grade: ")
                birthday = input("Enter new student birthday (YYYY-MM-DD): ")
                age = int(input("Enter new student age: "))
                s.update({"name": name, "subject": subject, "marks": marks, "grade": grade, "birthday": birthday, "age": age})
                print("Student record updated successfully!")
                break
        else:
            print(f"No student found with ID {id}.")

    elif choice == '4':
        delete_id = int(input("Enter student ID to delete: "))
        for s in students:
            if s['id'] == delete_id:
                students.remove(s)
                print("Student record deleted successfully!")
                
    elif choice == '5':
        subjects = set(s['subject'] for s in students)
        print("Subjects offered:")
        for subject in subjects:
            print(subject)
            
    elif choice == '6':
        print("Exiting the program. Goodbye!"),
        break
    