name=input("Enter Student Name:")
rollno=int(input("Enter Student Roll No."))


english=int(input("Enter English Marks:"))
punjabi=int(input("Enter Punjabi Marks:"))
chemistry=int(input("Enter Chemistry Marks:"))
physics=int(input("Enter Physics Marks:"))
mathematics=int(input("Enter Mathematics Marks:"))
total=english+punjabi+chemistry+physics+mathematics

percentage=total/5
print("----STUDENT RESULT----")
print("Name:",name)
print("Roll No.:",rollno)
print("Student Marks Total:",total)
print("Student Percentage:",percentage)