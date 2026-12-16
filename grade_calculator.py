print("===== STUDENT GRADE CALCULATOR =====")
name = input("Enter student name:")
marks = float(input("Enter student marks:"))
if marks >= 80 and marks <= 100:
    grade = "A"
elif marks >=70:
    grade="B"  
elif marks >=60:
    grade="C"     
elif marks >=50:
    grade="D"     
elif marks >=0:
    grade="F" 
else:
    grade ="Invalid marks"        
print("\n===== RESULTS =====")    
print("Student:",name)
print("Marks:",marks)
print("Grade:",gradenew h)