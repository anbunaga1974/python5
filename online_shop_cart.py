class Billing:
   def __init__(self,n):
      self.n=n
      self.items=[]
      self.subtotals=[]
   def getinput(self):
      for i in range(self.n):
         print(f"\nEnter details of items{i+1}:")
         name=input("Enter item name:")
         quantity=int(input("Enter quantity:"))
         price=int(input("Enter price:"))
         self.items.append((name,quantity,price))
   def subtotal(self):
      for item in self.items:
         sub=item[1]*item[2]
         self.subtotals.append(sub)
   def total(self):
      t=sum(self.subtotals)
      print("Total:",t)
      if t>3000:
         d=t*0.10
      else:
         d=0
      t=t-d
      print("After discount:",t)
      gst=t*0.05
      t=t+gst
      print("GST:",gst)
      print("Final Amount:",t)
n=int(input("Enter no. of items:"))
bill=Billing(n)
bill.getinput()
print("Items:",bill.items)
bill.subtotal()
print("Subtotals:",bill.subtotals)
bill.total()
