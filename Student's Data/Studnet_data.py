import json as js
import Functions as F

while True:
 print("<-----Entry----->")

 print(
       "\n1.Add student(1)" 
       "\n2.Update Student Details(2)" 
       "\n3.Show Student Details(3)" 
       "\n4.Show all Students(4)" 
       "\n5.Delete Student Details(5)"
      )
 
 chs=int(input("\nChoose option : "))

 if chs==1:
  F.add_student()
  try:
    js.dump(F.dict1, open("Student.json", "w"))
  except:
    print("Error")
 

 elif chs==2:
  F.update_student()
  try:
    js.dump(F.dict1, open("Student.json", "w"))
  except:
    print("Empty Student Data\n")


 elif chs==3:
  F.show_student()


 elif chs==4:
  F.all_student()


 elif chs==5:
   F.delete_student()


 else:
  print("You choose option not in the list")
