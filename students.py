students = []
while True:
    print("\n=====STUDENT MANAGEMENT SYSTEM=====")
    print("1. Add Student")
    print("2. view Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    #add
    if choice == "1":
        sid = input("Enter Student ID : ")
        name = input("Enter Student Name : ")
        course = input("Enter Student Course : ")

        student = {
            'id' : sid,
            'name' : name,
            'course' : course
        }
        
            
        students.append(student)
        
        print("student added successfully")
    #view
    elif choice == "2":
        if len(students) == 0:
            print("No Students Found")

        else:
            print("\n--- Student Records ---")

            for s in students:
                print("ID:", s["id"])
                print("Name:", s["name"])
                print("Course:", s["course"])
                print("----------------------")
    elif choice == "3":
        sid = input("Enter Student ID to Search: ")

        found = False

        for s in students:

            if s["id"] == sid:

                print("Student Found")
                print("ID:", s["id"])
                print("Name:", s["name"])
                print("Course:", s["course"])

                found = True
                break

        if found == False:
            print("Student Not Found")
    #Update
    elif choice == "4":

        sid = input("Enter Student ID to Update: ")

        found = False

        for s in students:

            if s["id"] == sid:

                new_name = input("Enter New Name: ")
                new_course = input("Enter New Course: ")

                s["name"] = new_name
                s["course"] = new_course

                print("Student Updated Successfully")

                found = True
                break

        if found == False:
            print("Student Not Found")
    # DELETE STUDENT
    elif choice == "5":

        sid = input("Enter Student ID to Delete: ")

        found = False

        for s in students:

            if s["id"] == sid:

                students.remove(s)

                print("Student Deleted Successfully")

                found = True
                break

        if found == False:
            print("Student Not Found")

         
    # EXIT
    elif choice == "6":

        print("Thank You")
        break

    else:
        print("Invalid Choice")
    
