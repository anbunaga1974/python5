class student:
    def __init__(self,name,m1,m2,m3,m4,m5,roll_no):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        self.m4 = m4
        self.m5 = m5
        self.roll_no = roll_no
    def total(self,m1,m2,m3,m4,m5):
        total=m1+m2+m3+m4+m5
        return total
    def avg(self,total):
        avg=total/5
        return avg
    def grade(self,avg):
        if avg>=90:
            return "A"
        elif avg>=80:
            return "B"
        elif avg>=70:
            return "C"
        elif avg>=60:
            return "D"
        else:
            return "Fail"
    def display(self,total,avg,grade):
        print("Name:",self.name)
        print("Roll no:",self.roll_no)
        print("m1:",self.m1)
        print("m2:",self.m2)
        print("m3:",self.m3)
        print("m4:",self.m4)
        print("m5:",self.m5)
        print("Total:",self.total(self.m1,self.m2,self.m3,self.m4,self.m5))
        print("average:",self.avg(total))
        print("grade:",self.grade(avg))
name=input("Enter student name:")
roll_no=int(input("Enter roll no.:"))
m1=int(input("Enter mark1:"))
m2=int(input("Enter mark2:"))
m3=int(input("Enter mark3:"))
m4=int(input("Enter mark4:"))
m5=int(input("Enter mark5:"))
s=student(name,m1,m2,m3,m4,m5,roll_no)
s.total(m1,m2,m3,m4,m5)
s.avg(s.total(m1,m2,m3,m4,m5))
s.grade(s.avg(s.total(m1,m2,m3,m4,m5)))
s.display(total=s.total(m1,m2,m3,m4,m5),avg=s.avg(s.total(m1,m2,m3,m4,m5)),grade=s.grade(s.avg(s.total(m1,m2,m3,m4,m5))))









