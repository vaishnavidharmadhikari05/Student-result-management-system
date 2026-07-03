import json
from student import Student

class StudentManager:
    
    def __init__(self):
        self.student_records={}


    def get_valid_marks(self, subject):

        while True:
            try:
                marks = int(input(f"{subject}: "))

                if marks < 0 or marks > 100:
                    print("Marks should be between 0 and 100.")
                    continue

                return marks

            except ValueError:
                print("Only numeric input is accepted!")

                

    def add_student(self):

     while True:

        try:
            roll = int(input("Enter the Roll No : "))
        except ValueError:
            print("Only Numeric Input Accepted!")
            continue

        if roll in self.student_records:
            print("Student with the given roll no already exists!")
            continue

        name = input("Enter the Name of the student : ")

        marks = {
            "Mathematics": self.get_valid_marks("Mathematics"),
            "Physics": self.get_valid_marks("Physics"),
            "Chemistry": self.get_valid_marks("Chemistry"),
            "English": self.get_valid_marks("English"),
            "Computer Science": self.get_valid_marks("Computer Science")
        }

        new_student = Student(roll, name, marks)
        self.student_records[roll] = new_student
        self.save_records()
        print("\nStudent Added Successfully!\n")
        break

        
            
    def search_student(self):
        while True:
         try:
          roll=int(input("Enter the Roll No you want to search : "))
         except ValueError:
          print("Only Numeric Value Accepted ! ")
          continue
         
         if roll in self.student_records:
            found_student=self.student_records[roll]
            print("Roll No : ", found_student.roll_no)
            print("Name    : ", found_student.name)
            print("Marks   : ",found_student.marks)
            while True:

             choice = input("\nDo you want to generate the report card? (yes/no): ").lower()

             if choice == "yes":
                found_student.report_card()
                return

             elif choice == "no":
                print("Returning...")
                return

             else:
                print("Invalid Input! Please enter yes or no.")

         else:
          print("Student Not Found!")
          print('\n')

    
    def update_student(self):
      
      while(True):
          try:
           roll=int(input("Enter the roll no : "))
          except ValueError:
           print("Only Numeric Input Excepted! ")
           continue

          if roll not in self.student_records:
           print("Student with this roll no not found !")
           continue
      
          else:
           student=self.student_records[roll]
           print("-------------CURRENT DETAILS------------")
           print("Roll no : ",student.roll_no)
           print("Name    : ",student.name )
           print("Marks : ")

           for subject,mark in student.marks.items():
            print(f"{subject}: {mark}")
            
         
          while(True):
             
             print("\n ========Update Menu=======")
             print("1.Update Name of the student")
             print("2.Update Marks of student")

             try:
                  choice=int(input("Enter your choice (1 or 2) : "))
             except ValueError:
                  print("Only Numeric Input Accepted!")
                  continue

             if  choice <= 0 or choice >2:
                     print("Invalid Input!")
                     continue

             elif choice == 1 :
                student.name=input("Enter the new name : ")
                self.save_records()
                print("Name Updated Successfully!")

             elif choice == 2:
                
               subjects_available = {
                1: "Mathematics",
                2: "Physics",
                3: "Chemistry",
                4: "English",
                5: "Computer Science"
                }
                
               print("\n Select Subject ")

               for key,value in subjects_available.items():
                  print(f"{key} : {value}")

               try:
                subject_choice = int(input("Enter your choice: "))
               except ValueError:
                print("Only Numeric Input Accepted!")
                continue
               
               if subject_choice not in subjects_available.keys():
                  print("Subject Not Found !")
                  continue
               
               subject_to_be_updated=subjects_available[subject_choice]

               student.marks[subject_to_be_updated]=self.get_valid_marks(subject_to_be_updated)
               self.save_records()
               print("Marks Updated Successfully !")
               print('\n')

             else:
              print("Invalid Choice!")
              continue

             while True:

               more_updation = input("\nDo you want to update anything else? (yes/no): ").lower()

               if more_updation == "yes":
                 break

               elif more_updation == "no":
                 print("Returning...")
                 return

               else:
                 print("Please enter yes or no.")


    def delete_student(self):
       
       while True:
          try:
           print('\n')
           roll=int(input("Enter the roll no : "))
          except ValueError:
           print("Only Numeric Input Excepted! ")
           continue

          if roll not in self.student_records:
           print("Student with this roll no not found !")
           continue
          
          student=self.student_records[roll]

          print("Roll No : ",student.roll_no)
          print("Name    : ",student.name)
          print("Marks : ")
          
          for subject,mark in student.marks.items():
            print(f"{subject}: {mark}")

          confirmation=input("Are you sure you want to delete (yes/no) : ").lower()

          if confirmation == "yes":

           del self.student_records[roll]
           self.save_records()
           print("Student Deleted Successfully!")
           print('\n')
           return

          elif confirmation == "no":
           print("Deletion Cancelled!")
           print('\n')
           return

          else:
           print("Please enter yes or no.")


    def display_all_students(self):

     if not self.student_records:
        print("No Students Found!")
        return

     print("-" * 80)
     print(
        f"{'Roll No':<15}"
        f"{'Name':<25}"
        f"{'Percentage':<20}"
        f"{'Result':<10}"
      )
     print("-" * 80)

     for student in self.student_records.values():

        print(
            f"{student.roll_no:<15}"
            f"{student.name:<25}"
            f"{student.calculate_percentage():<20.2f}"
            f"{student.status():<10}"
        )

     print("-" * 80)


    def display_class_topper(self):
       
       if not self.student_records:
          print("No Students Found !")
          return
       
       topper=list(self.student_records.values())[0]
       
       for student in self.student_records.values():
          
          if student.calculate_percentage()> topper.calculate_percentage():
             topper=student

       print("Roll No :", topper.roll_no)
       print("Name :", topper.name)
       print("Percentage :", topper.calculate_percentage())



    def failed_students(self):
      
      found=False
      for student in self.student_records.values():
   
         if student.status()=="FAIL":
            found=True
            print("\nRoll No :", student.roll_no)
            print("Name    :", student.name)
            print("Failed Subjects :")

            for subject,mark in student.marks.items():
               if mark < 40:
                    print(subject, ":", mark)

            print("-" * 60)

      if not found:
         print("No Sudents Found !" )

    def display_ranks(self):
       
       student_ranks=list(self.student_records.values())
       student_ranks.sort(key=lambda student:student.calculate_percentage(),reverse=True)

       rank=1
       for student in student_ranks:
          print(f"Rank {rank}")
          print("Roll No : ",student.roll_no)
          print("Name : ",student.name)
          print("Percentage:", f"{student.calculate_percentage():.2f}%")
          print("-" * 50)

          rank += 1 
          

        
    def save_records(self):
   
     data = {}
     for roll,student in self.student_records.items():
        data[str(roll)]={
         "Name" : student.name,
         "Marks": student.marks
       }
     with open ("student_list.json","w") as file:
      json.dump(data,file,indent=4)

     print("Records Saved Successfully !")

    


    def load_records(self):

     try:
        with open("student_list.json", "r") as file:
            data = json.load(file)

        self.student_records = {}

        for roll, student in data.items():

            new_student = Student(
                int(roll),
                student["Name"],
                student["Marks"]
            )

            self.student_records[int(roll)] = new_student

        

     except FileNotFoundError:
        print("No saved records found!")

     except json.JSONDecodeError:
        print("File is empty or corrupted!")

    
