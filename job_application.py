import json
def load_data():
  try:
      with open("applicants.json","r")as f:
         return json.load(f)
  except FileNotFoundError:
      return[]
applicants= load_data()
def add_application():
     name = input("enter applicant's name  ")
     company = input("add the company name  ")
     status = input("enter the application status- applied/interview/withdrawn/rejected/accepted   ")
     title = input("add the job title applied for  ")
     new_applicant= {"name":name, "company":company,"status":status,"title":title}
     applicants.append(new_applicant)
     return applicants
def filter_applications():
     a = input("filter out applications by 1.company  2.application status  3.job title   enter your choice no.  ")    
     if a== "1":
         com = input("enter company name  ")
         for i in applicants:
              if i["company"].lower() == com.lower():
                   print(i["name"],"      ",i["title"],"  -   ",i["status"])
     elif a== "2":
          com = input("1. applied  2.interview   3.withdrawn  4.rejected  5.accepted  ")
          for i in applicants:
             if i["status"].lower() == com.lower():
                  print(i["name"],"      ",i["title"],"  -  ",i["company"])
     elif a== "3":
           com = input("enter the job title  ")
           for i in applicants:
              if i["title"].lower() == com.lower():
                  print(i["name"],"      ",i["status"],"  -  ",i["company"])
     else :
             print("enter a valid filter no.  ")

def show_applications():
     for i in applicants:
         print(i["name"] ," - ",i["company"],"   -  ",i["status"])
      
choice = "1"                
while choice!="4":
  choice = input("1.add applicant 2.filter out applicants 3.show all applications 4.exit  enter your choice no.  ")
  if choice== "1":
       add_application()
  elif choice== "2":
       filter_applications()
  elif choice== "3":
       show_applications()
  elif choice== "4":
       break     
  else :
       print("enter a valid choice no.  ")

with open("applicants.json","w")as f:
     json.dump(applicants, f, indent = 4)






     
          


