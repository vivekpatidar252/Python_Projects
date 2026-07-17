import csv
def display():
     with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'r') as f:
                      reader = csv.reader(f)
                      next(reader)

                      for row in reader :
                                print('Roll no :', row[0])
                                print('Name :' ,row[1])
                                print('Maths:' , row[2])
                                print('Physics :' , row[3])
                                print('Chemistry :',row[4])
                                print("------------------------")

def search_student():
                            roll_no = int(input("Enter the Roll No :"))           
                            with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'r') as p:
                                                    reader1 = csv.reader(p)
                                                    next(reader1) 
                                                    found = False
                                                    for row in reader1 :
                                                                    
                                                                    if roll_no == int(row[0])  :
                                                                            print('Roll no :', row[0])
                                                                            print('Name :' ,row[1])
                                                                            print('Maths:' , row[2])
                                                                            print('Physics :' , row[3])
                                                                            print('Chemistry :',row[4])   
                                                                            found = True
                                                                            break
                                                    
                                                    if not found :
                                                            print("Student Not Found")   


def topper():
        topper = None
        max_marks = -1
        with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'r') as f:
                      reader = csv.reader(f)
                      next(reader)

                      for row in reader:
                              mark = int(row[2]) + int(row[3]) + int(row[4])
                              if mark > max_marks:
                                      max_marks = mark
                                      topper = row

                      print("Roll No :", topper[0])
                      print("Name :", topper[1])
                      print("Maths :", topper[2])
                      print("Physics :", topper[3])
                      print("Chemistry :", topper[4])
                      print("Total Marks :", max_marks)
                                                    
def average():
        total_marks = 0
        stu = 0
        with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'r') as f:
                      reader = csv.reader(f)
                      next(reader)

                      for row in reader:
                              marks = int(row[2]) + int(row[3]) + int(row[4])
                              total_marks = total_marks + marks 
                              stu = stu + 1     

                      
                      average = total_marks/stu
                      print(average)

def highest():
          maths = 0
          physics = 0
          chemistry = 0

          with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'r') as f:
                      reader = csv.reader(f)
                      next(reader)

                      for row in reader:
                              if int(row[2]) > maths:
                                      maths = int(row[2])

                              if int(row[3]) > physics:
                                      physics = int(row[3])

                              if int(row[4]) > chemistry:
                                      chemistry = int(row[4])


          print("Highest maths marks" , maths)
          print("Highest physics marks" , physics)
          print("Highest chemistry marks" , chemistry)

def ADD():
        Roll_NO =  input(" Enter Roll no" )
        Name = input(" Enter Name " ) 
        Maths = input("Enter Maths Marks " )   
        Physics = input("Enter Physics Marks" )  
        Chemistry = input("Enter Chemistry Marks" )  

        with open('CSV_DATA_ANALYZER/DATA/student.csv' , 'a' , newline="") as f:
             writer =  csv.writer(f)
        
             ans = [Roll_NO , Name , Maths , Physics , Chemistry ]
             writer.writerow(ans)

        print("Student Added Succesfully ")     