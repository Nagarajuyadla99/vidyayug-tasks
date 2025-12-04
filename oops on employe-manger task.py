class Employee:
    def __init__(self,name,age,salary,job,company="VIDYAYUG",**extra):
        self.name=name
        self.age=age
        self.salary=salary
        self.job=job
        self.company=company
        self.extra=extra
        
    def update_data(self,**updates):
        for key,value in updates.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                self.extra[key]=value
    def display(self):
        e1=(f"----- Employee Details -----")
        print(e1)
        print(f"Name     : {self.name}")
        print(f"Age      : {self.age}")
        print(f"Salary   : {self.salary}")
        print(f"Company  : {self.company}")
        print(f"Job Role : {self.job}")


        if self.extra:
            print("Extra Fields:")
            for key, value in self.extra.items():
                print(f"  {key} : {value}")

        print("----------------------------\n")

class Manager(Employee):
    def __init__(self,name,age,salary,team_members=0,job="MANAGER",**extra):
        super().__init__(name,age,salary,job,**extra)
        self.team_members=team_members
    def display(self):
        print("---------MANAGER DASH BOARD---------")
        super().display()
        print(f"TEAM MEMBERS:{self.team_members}")
        print(f"----------END--------")
        


emp1=Employee("name",23,60000,"DEV")
emp1.display()

mng=Manager("hari",24,600000,12,location="hyd")
mng.display()









'''emp1=Employee("krishna",23,45000,"DEVOLPER")
emp1.display()
emp1.update_data(location="HYD",amount=89000)
emp1.display()
mng=Manager("ramu",24,600000,12,location="hyd")
mng.display()
emp1=Employee("krishna",54,300000,"dev",pin=200020)
emp1.display("ramu",)'''
