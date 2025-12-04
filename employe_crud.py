def employe_details(raw_data):
    emp_id,name,age,department,salary=raw_data.split(",")
    return{
        "EMP_ID":int(emp_id),
        "Name":name,
        "AGE":int(age),
        "Department":department,
        "salary":float(salary)
    }
def add_employe(employe_list,raw_data):
    employe=employe_details(raw_data)
    employe_list.append(employe)
    print(" Employe details  added successfully!")


def update_employe(employe_list,emp_id,field,new_value):
    for emp in employe_list:
        if emp['EMP_ID'] == emp_id:
            if field == 'name':
                emp["Name"] = new_value
            elif field == 'age':
                emp["Age"] = int(new_value)
            elif field == 'department':
                emp["Department"] = new_value
            elif field == 'salary':
                emp["salary"] = float(new_value)
            emp[field] = new_value
            print("Employe details updated successfully!")
        else :
            print("Employe ID not found.")
def delete_employe(employe_list,emp_id):
    for emp in employe_list:
        if emp['EMP_ID'] == emp_id:
            employe_list.remove(emp)
            print("Employee details deleted successfully!")
        else:
            print ("Employe ID not found.")
def view_employe(employe_list):
    print("Employe Details:")
    for emp in employe_list:
        print(emp)
def greeting_massages(firstname,lastname,department,designation):
    fullname=f"New Employee  Welcome  {firstname}+{lastname}"
    
    massage=(f" {fullname} \n"
          f" Your designation is {designation}.\n"
          f" You are assigned to the {department} department.\n"
          " New Employee  Welcome aboard!")
    return massage


employe=[]

'''add_employe(employe,'1001,ramu,30,IT,50000')
add_employe(employe,'1002,suresh,28,HR,45000')
add_employe(employe,'1003,anil,35,Finance,60000')
view_employe(employe)
update_employe(employe,1002,'salary',48000)
view_employe(employe)
add_employe(employe,'1004,vikas,32,IT,52000')
add_employe(employe,'1005,deepak,29,Marketing,47000')
view_employe(employe)
delete_employe(employe,1003)
view_employe(employe)
update_employe(employe,1004,'department','sales')
view_employe(employe)
update_employe(employe,1005,'salary',31)
view_employe(employe)'''
print(greeting_massages("ramu","kumar","IT","Developer"))

