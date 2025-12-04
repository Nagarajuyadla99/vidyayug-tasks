'''def work_employe(**kwargs):
    employee={
    "name":kwargs.get("name","value"),
    "age":kwargs.get("age",0),
    "salary":kwargs.get("salary",0.0),
    "designation":kwargs.get("designation","value"),
    "company":kwargs.get("company","VIDYAYUG"),
      }
    employee.update(kwargs)
    return employee
def add_employes(employe_list,**kwargs):
    for emp in employe_list:
        if emp["name"]== kwargs.get("name"):
            print("already exsits")
            return
    new_emp = work_employe(**kwargs)
    employe_list.append(new_emp)
    print("employee created successfully")

def update_employe(employe_list,name,**updates):
    for emp in employe_list:
        if emp["name"]==name:
            emp.update(updates)
            print("update will save")
            return
    print("employee not found")
def display_employes(employe_list):
    for emp in employe_list:
        print(emp)
def delete_employes(employe_list,name):
    for emp in employe_list:
        if emp["name"]== name:
            employe_list.remove(emp)
            print("employee Details successfully Deleted")
            return
        print("employee details not found")
employees=[]


add_employes(employees,name="ramu",age=54,salary=899000,designation="DEV")
add_employes(employees,name="ravi",age=54,salary=899000,designation="DEV")
display_employes(employees)
update_employe(employees,"ravi",salary=900000)
display_employes(employees)
delete_employes(employees,"ravi")
display_employes(employees)

'''
def work_employe2(**kwargs):
    values={
        "name":"unknown",
        "age":0,
        "salary":0.0,
        "company":"VIDYAYUG",
        "job":"INTERNSHIP"
        }
    values.update(kwargs)
    return values

def add_employe2(employe_list,**kwargs):
    employee=work_employe2(**kwargs)
    employe_list.append(employee)
    print("new employe enrolled")

def update_employe2(employe_list, name, **updates):
    for emp in employe_list:
        if emp["name"] == name:
            emp.update(updates)
            print(f"{name} Data updated successfully")
            return  

    print("Employee not found")

def delete_employe2(employe_list,name):
    for emp in employe_list:
        if emp["name"]==name:
            employe_list.remove(emp)
            print("Employee data will deleted successfully")
            return

        print("Name ERROR will gate please correct NAME")
            
def display_employe2(employe_list):
    for emp in employe_list:
        print(f"{emp}")
        
employees=[]


add_employe2(employees,name="shiva",age=23,salary=90000)
display_employe2(employees)
update_employe2(employees,"shiva",age=54)
display_employe2(employees)







'''add_employe2(employees,name="ramu",age=22,salary=90000)
display_employe2(employees)
add_employe2(employees,name="raju",age=24,salary=60000)
display_employe2(employees)
update_employe2(employees,"raju",salary=70005)
display_employe2(employees)
delete_employe2(employees,"raju")
display_employe2(employees)'''
