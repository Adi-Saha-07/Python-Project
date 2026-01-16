import json as js
dict1={}

def add_student():
     global dict1
     try: 
       x=int(input("Enter Roll Number : "))
     except:
       print("Enter Numeric Data")
       x=int(input("Enter Roll Number : ")) 

     try:
       y=input("Enter Name : ")
     except:
       print("Enter String Data")
       y=input("Enter Name : ")

     dict1.update({x:y})
     print("Student added successfully\n")


def update_student():
     if not dict1:
          print("Empty Student Data\n")
     elif dict1.items():
          x=int(input("Enter Roll Number to Update : "))
          if x not in dict1:
            print ("Student Not Found\n")
          else:
            y=input("Enter new name : ")
            dict1.update({x:y})
            print("Update Successfully\n")


def show_student():
     if dict1.items():
         roll=int(input("Enter Roll number : "))
         print(dict1.get(roll))
     elif not dict1:
         print("Empty Student Data\n")
     else:
         print("Student Not Found\n")

def all_student():
    if dict1.items():
        print(dict1.items())
    else:
        print("Empty Student Data\n")


def delete_student():
   try:
     if not dict1:
        print("Empty Student Data\n")
     else:
        roll=int(input("Enter Roll Number for delete :"))
        dict1.pop(roll)
        js.dump(dict1, open("Student.json", "w"))
        print("Delete Successfully\n")
   except:
     print("Student Not found\n")