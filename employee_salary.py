class employee:
    def __init__(self):
        self.name=input("Enter employee name:")
        self.id= int(input("Enter Id:"))
        self.basic_pay=int(input("Enter basic pay:"))
    def display(self):
        da=0.10*self.basic_pay
        hra=0.20*self.basic_pay
        gross=da+hra+self.basic_pay
        print("Employee Details...")
        print("Name:",self.name)
        print("ID:",self.id)
        print("DA:",da)
        print("HRA:",hra)
        print("Gross salary:",gross)
e=employee()
e.display()
