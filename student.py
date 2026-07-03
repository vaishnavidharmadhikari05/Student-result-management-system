class Student:
    def __init__(self,roll_no,name,marks:dict):
        self.roll_no=roll_no
        self.name=name
        self.marks=marks

    def calculate_total(self):
            total = sum(self.marks.values())
            return total
        
    def calculate_percentage(self):
            total=self.calculate_total()
            percentage=total/500*100
            return percentage
    
    def calculate_grade(self):
          grades={}

          for subject,mark in self.marks.items():

            if mark >= 90:
              grade = "A+"
            elif mark >= 80:
             grade = "A"
            elif mark >= 70:
              grade = "B"
            elif mark >= 60:
              grade = "C"
            elif mark >=50:
             grade = "D"
            elif mark >=40:
                grade="E"
            else:
                grade="F"

            grades[subject] = grade

          return grades
    
    def status(self):
        for mark in self.marks.values():
         if mark<40:
            return "FAIL"
        
        return "PASS"
    
    def report_card(self):
        grades=self.calculate_grade()
        

        print("="*120)
        print("\t\t\t\t\t\tSAPPHIRE MODERN SCHOOL")
        print("\t\t\t\t\t\t    REPORT CARD")
        print("="*120)
        print('\n')
        print("Student Name : ",self.name)
        print("Roll_No : ",self.roll_no)
        print('\n')
        print("-"*80)
        print(f"{'Subject':<30}{'Marks':30}{'Grade':<30}")
        print("-"*80)

        for subject,mark in self.marks.items():
          print(f"{subject:<30}{mark:<30}{grades[subject]:<30}")
        
        print("-"*80)
        print('\n')
        print(" Total Marks Obtained(out of 500) : ",self.calculate_total())
        print(" Percentage                       : ",self.calculate_percentage(),"%")
        print(" Result                           : ",self.status())
        print('\n')
        print("="*120)
        print('\n')

