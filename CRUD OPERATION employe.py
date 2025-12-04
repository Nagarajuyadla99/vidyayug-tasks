def employe_details(raw_data):
    emp_id,name,age,department,salary=raw_data.split(",")
    return{
        "id":int(emp_id),
        "name":name,
        "age":int(age),
        "department":department,
        "salary":float(salary)
    }
def add_employe(employe_list,raw_data):
    employee=employe_details(raw_data)
    employe_list.append(employee)
    print(" Employe details  added successfully!")


def update_employe(employe_list,emp_id,field,new_value):
    for emp in employe_list:
        if emp['id'] == emp_id:
            if field == 'name':
                emp[field] = new_value
            elif field=='age':
                emp[field]=int(new_value)
            elif field=='department':
                emp[field]=new_value
            elif field =='salary':
                emp[field]=float(new_value)
            
                
            print("Employe details updated successfully!")
            return
    print("Employe ID not found.")
def delete_employe(employe_list,emp_id):
    for emp in employe_list:
        if emp['id'] == emp_id:
            employe_list.remove(emp)
            print("Employee details deleted successfully!")
            return
    print ("Employe ID not found.")
def view_employe(employe_list):
    print("Employe Details:")
    for emp in employe_list:
        print(emp)

employes=[]

add_employe(employes,'1001,ramu,30,IT,50000')
add_employe(employes,'1002,suresh,28,HR,45000')
add_employe(employes,'1003,anil,35,Finance,60000')
view_employe(employes)
'''delete_employe(employe,1002)
view_employe(employe)
add_employe(employe,'1004,vinesh,43,sales,76000')
view_employe(employe)
update_employe(employe,1003,'age',45)
view_employe(employe)
add_employe(employe,'1004,dinesh,56,doctor,800000')
view_employe(employe)
delete_employe(employe,1004)
update_employe(employe,1004,'name','mukesh')
view_employe(employe)
view_employe(employe)
update_employe(employe,1004,'name','mukesh')
view_employe(employe)
update_employe(employe,1004,'salary',100)
view_employe(employe)

update_employe(employes,1003,'name','hari')
view_employe(employes)
update_employe(employes,1003,'name','dinesh')
view_employe(employes)
update_employe(employes,1003,'department','civils')
view_employe(employes)
update_employe(employes,1003,'age',47)
view_employe(employes)
add_employe(employes,'1005,hari,23,JUDICIAL,390000')
view_employe(employes)
delete_employe(employes,1003)

print("___________________________________")
def greeting_message(firstname,lastname,department,designation):
    global full_name
    full_name= f"{firstname}{lastname}"
    message=(f"welcome to {full_name}\n"
             f"your currently Department{department}\n"
             f"your Designation on {designation}"
        )
    
    return message

def display_message(full_name,department,designation):
    data=(
        f"HAPPY to say your newly appointed to our team as on {designation}\n"
        f"From GLOBAL TECH {department} solutions\n "
        f"\tFROM\n\tHR TEAM\n"
        f"\t{full_name}"
        )
     
    return data
firstname="ravi"
lastname="kumar"
department="SOWFTWARE"
designation="DEVELOPER"
print(greeting_message(firstname,lastname,department,designation))
print(display_message(full_name,department,designation))


def workers(workers_data):
    wroke_id,name,age,salary=workers_data
    return{
     "work_id"=int(work_id),
     "name"=name'''




add_employe(employes,'1001,giri,30,IT,60000')
view_employe(employes)




add_employe(employes,'1007,suresh,35,finance,50000')
view_employe(employes)















  
