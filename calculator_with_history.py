"""
### 🧮  Calculator_with_History.py

**Use for:** `functions`, `arguments`, `return`, `list methods`, `f-strings`

**Description:**
Create a calculator that can:

* Add, subtract, multiply, divide numbers using functions
* Store the result of each calculation in a list (history)
* Use `f-string` to print formatted results like:
  `Result of 5 + 3 is 8`
* Allow the user to view, clear, or filter history (e.g., only addition results)

---
"""

class Calculator:    
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
        self.new_list=None
    
    def add_num(self):
        self.new_list=[]
        x=self.num1+self.num2
        self.new_list.append(f"{self.num1} + {self.num2} = {x}")
        return self.new_list
    
    def sub_num(self):
        self.new_list=[]
        x=self.num1-self.num2
        self.new_list.append(f"{self.num1} - {self.num2} = {x}")
        return self.new_list
    
    def mul_num(self):
        self.new_list=[]
        x=self.num1*self.num2
        self.new_list.append(f"{self.num1} * {self.num2} = {x}")
        return self.new_list

    def div_num(self):
        if self.num2==0:
            return "Error: Cannot divide by zero"
        self.new_list=[]
        x=self.num1//self.num2
        self.new_list.append(f"{self.num1} // {self.num2} = {x}")
        return self.new_list
    

    def list_op(self):
        print("""
-----------------------------
        📋 List Operations
-----------------------------
    1. Clear History
    2. Append New Result
    3. Show History Length
-----------------------------
""")
        
op_list = [] 
while True:
    try:
        n1 = int(input("Enter the value of num1 : "))
        n2 = int(input("Enter the value of num2 : "))
    except ValueError as e:
        print("ERROR : ",e)    

    cal = Calculator(n1,n2) 
    def menu():
        print("""
    ---------Menu----------------
            1.ADD
            2.SUB
            3.MULTIPLY
            4.DIV
    ---------------------------------          
    """)           
    menu()      
    choice = int(input("Select your choice : "))
    if choice ==1:
        result = cal.add_num()
        print("---------------------------------------------------------")
        print(f"The sum of num1 :  {n1} and num2 : {n2} = ",result)
        print("----------------------------------------------------------")
        op_list.extend(result)
        cal.list_op()
        ch = int(input("Select the operation which you want to performance : "))
        if ch==1:
            op_list.clear()
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==2:
            i = input("Write which you want to input : ")
            op_list.append(i)
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==3:
            l_len=len(op_list)
            print("-------------------------")
            print("Lenth of list is : ",l_len)
            print("--------------------------")
        else:
            print("\n---------------------------")
            print("⚠️  Sorry, invalid choice!")
            print("---------------------------\n")
    elif choice ==2:
        result = cal.sub_num()
        print("---------------------------------------------------------")
        print(f"The sub of num1 :  {n1} and num2 : {n2} = {result}")
        print("---------------------------------------------------------")
        op_list.extend(result)
        cal.list_op()
        ch = int(input("Select the operation which you want to performance : "))
        if ch==1:
            op_list.clear()
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==2:
            i = input("Write which you want to input : ")
            op_list.append(i)
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==3:
            l_len=len(op_list)
            print("-------------------------")
            print("Lenth of list is : ",l_len)
            print("--------------------------")
        else:
            print("\n---------------------------")
            print("⚠️  Sorry, invalid choice!")
            print("---------------------------\n")

    elif choice ==3:
        result = cal.mul_num()
        print("---------------------------------------------------------")
        print(f"The mul  of num1 :  {n1} and num2 : {n2} = {result}")
        print("---------------------------------------------------------")
        op_list.extend(result)
        cal.list_op()
        ch = int(input("Select the operation which you want to performance : "))
        if ch==1:
            op_list.clear()
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==2:
            i = input("Write which you want to input : ")
            op_list.append(i)
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==3:
            l_len=len(op_list)
            print("-------------------------")
            print("Lenth of list is : ",l_len)
            print("--------------------------")
        else:
            print("\n---------------------------")
            print("⚠️  Sorry, invalid choice!")
            print("---------------------------\n")

    elif choice ==4:
        result = cal.div_num()
        print("---------------------------------------------------------")
        print(f"The div   of num1 :  {n1} and num2 : {n2} = {result}")
        print("---------------------------------------------------------") 
        op_list.extend(result)
        cal.list_op()
        ch = int(input("Select the operation which you want to performance : "))
        if ch==1:
            op_list.clear()
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==2:
            i = input("Write which you want to input : ")
            op_list.append(i)
            print("--------------------")
            print("Now list : ",op_list)
            print("---------------------")
        elif ch==3:
            l_len=len(op_list)
            print("-------------------------")
            print("Lenth of list is : ",l_len)
            print("--------------------------")
        else:
            print("\n---------------------------")
            print("⚠️  Sorry, invalid choice!")
            print("---------------------------\n")
    else:
        print("\n---------------------------")
        print("⚠️  Sorry, invalid choice!")
        print("---------------------------\n")

    again = input("Do you want to continue (yes/no) : ").strip().lower()
    if again =="yes":
        continue
    elif again =="no":
        print("\n-----------------------------------------")
        print("✅ Thank you for using the calculator!")
        print("👉 Hope you enjoyed the experience.")
        print("-----------------------------------------\n")        
        break
    else:
        print("\n-------------------------")
        print("❌ SORRY INVALID INPUT")
        print("-------------------------\n")
        break
