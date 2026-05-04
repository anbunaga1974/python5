class employee:
    def __init__(self,units):
        self.units=units
    def display(self):
        a=0
        if self.units <=100:
            a=0
        elif self.units <=200:
            a=a+(self.units-100)*1.5
        elif self.units <=300:
            a=a+((self.units-200)*2.5+(100*1.5))
        elif self.units <=400:
            a=a+((self.units-300)*4+(100*1.5)+(200*2.5))
        else:
            a=a+(((self.units-400)*5)+(100*1.5)+(200*2.5)+(300*4))
        print("Units:",self.units)
        print("Bill:",a)
e=employee()
e.display()

