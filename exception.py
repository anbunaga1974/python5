class ExceptionDemo:
    def divide(self):
        try:
            a=int(input("Enter numerator:"))
            b=int(input("Enter denominator:"))
            result=a/b
            print("Result:",result)
        except ZeroDivisionError:
            print("Error: Divide by Zero occured")
        except ValueError:
            print("Error: Input is not an integer")
    def access_list(self):
        try:
            n=int(input("Enter no. of elements in the list:"))
            lst=[]
            for i in range(n):
                val=int(input(f"Enter element{i+1}:"))
                lst.append(val)
            print("List:",lst)
            index=int(input("Enter index to access element:"))
            print("Element at index",index,"is",lst[index])
        except IndexError:
            print("Error: Index is out of range")
        except ValueError:
            print("Error: Invalid input(Integer required)")
    def access_dict(self):
        try:
            d={}
            n=int(input("Enter no. of key-value pairs:"))
            for i in range(n):
                key=input(f"Enter key{i+1}:")
                value=int(input(f"Enter value for key '{key}':"))
                d[key]=value
            print("Dictionary:",d)
            search_key=input("Enter key to access value:")
            print("Value:",d[search_key])
        except KeyError:
            print("Error: Key not found in dictionary")
        except ValueError:
            print("Error: Invalid input(Value should be integer)")
obj=ExceptionDemo()
print("\n---Division Operation---")
obj.divide()
print("\n---List Access---")
obj.access_list()
print("\n---Dictionary Access---")
obj.access_dict()