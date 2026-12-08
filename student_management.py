
class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.next = None


class StudentManagement:
    def __init__(self):
        self.head = None

    # Add Student
    def add_student(self):
        roll = int(input("Enter Roll Number: "))

        temp = self.head
        while temp is not None:
            if temp.roll == roll:
                print("Roll Number Already Exists!")
                return
            temp = temp.next

        name = input("Enter Student Name: ")

        marks = []
        for i in range(5):
            mark = int(input("Enter Subject " + str(i + 1) + " Marks: "))
            marks.append(mark)

        new_student = Student(roll, name, marks)

        if self.head is None:
            self.head = new_student
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_student

        print("Student Added Successfully!")

    # Display Students
    def display_students(self):
        if self.head is None:
            print("No Students Found!")
            return

        temp = self.head

        while temp is not None:
            total = sum(temp.marks)
            average = total / 5

            print("\n------------------------")
            print("Roll Number:", temp.roll)
            print("Name:", temp.name)
            print("Subject Marks:", temp.marks)
            print("Total Marks:", total)
            print("Average:", average)

            temp = temp.next

    # Search Student by ID
    def search_student(self):
        roll = int(input("Enter Roll Number to Search: "))
        temp = self.head

        while temp is not None:
            if temp.roll == roll:
                print("\nStudent Found!")
                print("Roll Number:", temp.roll)
                print("Name:", temp.name)
                print("Marks:", temp.marks)
                print("Total:", sum(temp.marks))
                print("Average:", sum(temp.marks) / 5)
                return

            temp = temp.next

        print("Student Not Found!")

    # Delete Student
    def delete_student(self):
        roll = int(input("Enter Roll Number to Delete: "))

        temp = self.head
        prev = None

        while temp is not None:
            if temp.roll == roll:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Student Deleted Successfully!")
                return

            prev = temp
            temp = temp.next

        print("Student Not Found!")

    # Edit Student Details
    def edit_student(self):
        roll = int(input("Enter Roll Number to Edit: "))
        temp = self.head

        while temp is not None:
            if temp.roll == roll:
                print("\nStudent Found!")
                print("1. Edit Name")
                print("2. Edit Subject Marks")
                print("3. Edit Both")

                choice = int(input("Enter Choice: "))

                if choice == 1 or choice == 3:
                    temp.name = input("Enter New Name: ")

                if choice == 2 or choice == 3:
                    marks = []
                    for i in range(5):
                        mark = int(input("Enter Subject " + str(i + 1) + " Marks: "))
                        marks.append(mark)

                    temp.marks = marks

                if choice in [1, 2, 3]:
                    print("Student Updated Successfully!")
                else:
                    print("Invalid Choice!")

                return

            temp = temp.next

        print("Student Not Found!")


# Main Program
s = StudentManagement()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Delete Student")
    print("5. Edit Student Details")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        s.add_student()

    elif choice == 2:
        s.display_students()

    elif choice == 3:
        s.search_student()

    elif choice == 4:
        s.delete_student()

    elif choice == 5:
        s.edit_student()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
