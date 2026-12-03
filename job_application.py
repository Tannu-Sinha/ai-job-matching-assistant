import json
def load_data():
  try:
      with open("applicants.json","r")as f:
         return json.load(f)
  except FileNotFoundError:
      return[]
applicants= load_data()
def save_application():
     with open("applicants.json","w")as f:
          json.dump(applicants, f, indent=4)
def add_application():
     u_id= max([i["id"] for i in applicants], default=0)+1
     name = input("enter applicant's name  ")
     company = input("add the company name  ")
     status = input("enter the application status- applied/interview/withdrawn/rejected/accepted   ")
     title = input("add the job title applied for  ")
     new_applicant= {"id":u_id,"name":name, "company":company,"status":status,"title":title}
     applicants.append(new_applicant)
     return applicants
def filter_applications():
     a = input("filter out applications by 1.company  2.application status  3.job title   enter your choice no.  ")    
     if a== "1":
         com = input("enter company name  ")
         for i in applicants:
              if i["company"].lower() == com.lower():
                   print(i["id"],"      ",i["name"],"      ",i["title"],"  -   ",i["status"])
     elif a== "2":
          try:
            com = int(input("1. applied  2.interview   3.withdrawn  4.rejected  5.accepted  enter choice no.  "))
          except ValueError:
               print("enter a valid no.")
          if com ==1:
               stat="applied"
          elif com ==2:
               stat="interview"
          elif com ==3:
               stat="withdrawn"
          elif com ==4:
               stat="rejected"
          elif com ==5:
               stat="accepted"
          else:
               print("enter a valid choice no.")
          for i in applicants:
             if i["status"].lower() == stat:
                  print(i["id"],"      ",i["name"],"      ",i["title"],"  -  ",i["company"])
     elif a== "3":
           com = input("enter the job title  ")
           for i in applicants:
              if i["title"].lower() == com.lower():
                  print(i["id"],"     ",i["name"],"      ",i["status"],"  -  ",i["company"])
     else :
             print("enter a valid filter no.  ")

def show_applications():
     for i in applicants:
         print("Id",i["id"],"    ",i["name"] ," - ",i["company"],"   -  ",i["status"])
     if not applicants:
          print("no applications added yet")
          return
def edit_application():
     try:
         a = int(input("enter the application id you want to edit  "))
     except ValueError:
         print("enter a valid no.")
     for i in applicants:
        if i["id"] == a: 
            try:
                 choice = int(input("1.name 2.company 3.status of application 4.job title    enter choice no.   "))
            except ValueError:
                 print("enter a valid no.")
            if choice==1:
                 i["name"] = input("enter new name  ")
            elif choice==2:
                  i["company"] = input("enter new company  ")
            elif choice==3:
                  i["status"] = input("enter updated status of application  ")
            elif choice==4:
                  i["title"] = input("enter new job title  ")
            else:
                    print("kindly enter a valid choice no.  ")
            return
        
def delete_application():
       try:
            a= int(input("enter the id of application you want to delete  "))
       except ValueError:
            print("enter a valid no.")
       for i in applicants:
           if i["id"] == a:
                 applicants.remove(i)
                 print("deleted")
           else:
                 print("no application with id", a)
choice = "1"                
while choice!="6":
  choice = input("1.add applicant 2.filter out 3.show applications 4.edit 5.delete 6.exit  enter your choice no.  ")
  if choice== "1":
       add_application()
       save_application()
  elif choice== "2":
       filter_applications()
  elif choice== "3":
       show_applications()
  elif choice== "4":
       edit_application()
       save_application()
  elif choice== "5":
       delete_application()
       save_application()
  elif choice== "6":
       break     
  else :
       print("enter a valid choice no.  ")






     
          


