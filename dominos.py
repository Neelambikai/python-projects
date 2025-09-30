#Dominos clone
import random
class Dominos:
    #Data required
    menu={
        "veg":{"margerita":129,"chesse_and_corn":169,"peppi_paneer":260,"veg_loaded":210,"tomato_tangi":170},
        "non_veg":{"peppper_barbeque":199,"non_veg_loaded":169,"chicken_sausage":200},
        "snacks":{"garlic_bread":120,"zingy":59,"chicken_cheese_balls":170},
        "desserts":{"choco_lava":100,"mousse cake":169},
        "drinks":{"coke":90,"pepsi":78,"sprite":50}
    }
    def __init__(self,name,email,phno):
        self.name=name
        self.email=email
        self.phno=phno
        self.login_status=False  #to validate otp
        self.cart={}  #  to store orders

        #MAIN PROGRAM
        while True:
            if not self.login_status:
                print("-----------WELCOME TO DOMINOS 🍕 APP----------")
                print("login")
                ch=input("Do you want to Login?(y/n):").lower()
                if ch=='y':
                    self.login()
            if self.login_status:
                print("user 👤:",self.name)
                print("Enter 1: Order")
                print("Enter 2: Show cart")
                print("enter 3: Logout")
                choice=int(input("Enter choice:"))
                if choice==1:
                    self.order()
                elif choice==2:
                    self.show_cart()
                elif choice==3:
                    self.logout()
                else:
                    print("Invalid choice")

    @staticmethod
    def validate_otp(value):
        while True:
            print("-----------------------------------------")
        
            og_otp=random.randint(1000,9999)
            print(f"An otp has been sent to {value}")
            print(f"Your dominos otp is:{og_otp}")
            otp=int(input("Enter the otp:"))
            if otp==og_otp:
               print("Login Successful ✅")
               return True
            else:
               print("Incorrect otp.  Enter Correct otp...")

    def login(self):
        print("Enter 1: Login with Phone")
        print("Enter 2: Login with Email")
        ch=int(input("Enter choice:"))
        if ch==1:
            #phone no validation
            phno=int(input("Enter phno:"))
            if phno==self.phno:
                state=self.validate_otp(phno) #True
                self.login_status=state
            else:
                print("Incorrect phno")
        elif ch==2:
            #email validation
            email=input("Enter email:")
            if email==self.email:
                state=self.validate_otp(email)
                self.login_status=state
            else:

                print("Incorrect Email")
        else:
            print("Invalid choice")

    def order(self):
        print("----------Dominos Menu------------")
        for category in Dominos.menu:   #display category
            print(category)
        cat=input("enter category: ")
        if cat in Dominos.menu:
            d=Dominos.menu[cat]
            for item in d:     #display items o respective category
                print(item,"           rs.",d[item])
            item=input("enter item: ")
            if item in d:
                q=int(input("enter quantity: "))
                if item in self.cart:
                    self.cart[item]+=d[item]*q  #var[key]=new val
                else:
                    self.cart[item]=d[item]*q
                print(f"{item} added to the cart 🛒")
                print(self.cart)
                
            else:
                print(f"{item} is not available ❌❌")     

        else:
            print(f"{cat} is not available ❌")        


    def show_cart(self):
        print("-----------Dominos cart🛒------------")
        if self.cart!={}:
            total_bill=0
            for item in self.cart:
                total_bill+=self.cart[item]                
                print(item,'--------------------rs.',self.cart[item])
            print("total bill:            rs,",total_bill)
        else:
            print("cart is empty  please order")
        ch=input("Do you want to place order?(y/n)").lower()
        if ch=='y':
            print("thak you for placing the order 🙏😃")
            print("your order is on the way 🛵🛵")
            self.cart={}
    def logout(self):
        ch=input("Do you want to logout?(y/n):").lower()
        if ch=='y':
            self.login_status=False
            print("Logged out ✅")


ob=Dominos("Neelambikai","neelambikai123@gmail.com",9876543210)