from utils import display , search_student , topper , average , highest , ADD
while True :
            choice = input("""
                        1. Display student data
                        2. Search Student By Roll No
                        3. Exit
                        4. Find Topper Marks 
                        5. Find Average Marks  
                        6. Find highest 
                        7. Add Student     
                           
                        """)

            if choice == '1':
                    display()

            elif choice == '2':
                    search_student()
            elif choice == '3':
                        print("Thank you for using CSV Data Analyzer.")
                        break
            elif choice == '4':
                    topper()
            elif choice == '5':
                    average()  

            elif choice == '6':
                    highest() 

            elif choice == '7':
                    ADD()                       

            else :
                    print("Invalid Choice")                          

                 

        
