from student_manager import StudentManager

manager = StudentManager()
manager.load_records()

while True:

    print("\n" + "=" * 120)
    print("                                     STUDENT RESULT MANAGEMENT SYSTEM                                 ")
    print("=" * 120)

    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Display Topper of the Class")
    print("7. Display Failed Students")
    print("8. Display Ranks of all the Students ")
    print("9. Exit")
    

    print("=" * 120)

    try:
        choice = int(input("Enter your choice : "))

    except ValueError:
        print("Only Numeric Input Accepted!")
        continue

    if choice == 1:

        manager.add_student()

    elif choice == 2:

        manager.search_student()

    elif choice == 3:

        manager.update_student()

    elif choice == 4:

        manager.delete_student()

    elif choice == 5:

        manager.display_all_students()

    elif choice == 6:
         manager.display_class_topper()


    elif choice == 7:
        manager.failed_students()

    elif choice == 8:
        manager.display_ranks()

    elif choice == 9:
        print("\nThank You For Using Student Result Management System!")
        break
            
    else:

        print("Invalid Choice!")